"""Blender route: build a simple 3D model in Python, let Blender find its visible outlines, and
write a dictionary-style SVG in the same look as the kit drawings.

How a drawing is made (Scene.render):
  1. The scene script builds meshes with the helpers below (lathe, tube, box, prism, ball) and
     surface details as "decals": loose lines or small filled patches laid just above a surface.
  2. Blender's Grease Pencil Line Art finds the visible lines (outlines, sharp edges, lines where
     two objects meet, decal lines) with hidden lines removed. Three passes give three line weights.
  3. The stroke points are read straight from the Grease Pencil data and projected with our own
     orthographic camera, so there is no dependence on Blender's SVG exporter.
  4. A small z-buffer renderer (numpy) works out which visible surfaces face away from the light,
     which are insides seen through an opening, which are painted dark, and where the object's
     shadow falls on the ground. Those areas become hatch-filled regions in the SVG.
  5. Everything is written through kit.Drawing, so style.json governs these drawings too.

Run a scene script with plain python3 (bpy is installed as a module).
"""
import math
import os
import sys

import bpy  # must come before bmesh and mathutils
import bmesh
import numpy as np
from mathutils import Matrix, Vector, kdtree
import warnings

from skimage import measure, morphology

warnings.filterwarnings("ignore", category=FutureWarning)

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kit"))
from kit import Drawing, STYLE, n  # noqa: E402

SS = 5            # shading renderer: pixels per canvas unit
EPS = 0.004       # how far decals sit above the surface, as a fraction of scene size


def catmull(pts, per=8, closed=False):
    """Dense points on a smooth curve through pts (2D or 3D tuples)."""
    P = [Vector(p) for p in pts]
    m = len(P)
    if m < 3:
        return [tuple(p) for p in P]
    def g(i):
        return P[i % m] if closed else P[max(0, min(m - 1, i))]
    out = []
    for i in range(m if closed else m - 1):
        p0, p1, p2, p3 = g(i - 1), g(i), g(i + 1), g(i + 2)
        for j in range(per):
            t = j / per
            out.append(tuple(0.5 * ((2 * p1) + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t * t
                                    + (-p0 + 3 * p1 - 3 * p2 + p3) * t ** 3)))
    if not closed:
        out.append(tuple(P[-1]))
    return out


def rot(axis, deg):
    return Matrix.Rotation(math.radians(deg), 4, axis)


def move(x, y, z):
    return Matrix.Translation((x, y, z))


class Scene:
    def __init__(self):
        bpy.ops.wm.read_factory_settings(use_empty=True)
        self.col = bpy.context.scene.collection
        self.solids = []          # (object, style)
        self.decal_pts = []       # (world point, weight) for classifying decal strokes
        self.size = 1.0
        self.eps = 0.02           # how far painted details sit above a surface (scene units)

    # ------------------------------------------------------------------ mesh builders
    def _obj(self, name, bm, style, M=None, smooth=True):
        me = bpy.data.meshes.new(name)
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
        bm.to_mesh(me)
        bm.free()
        for p in me.polygons:
            p.use_smooth = smooth
        ob = bpy.data.objects.new(name, me)
        if M is not None:
            ob.matrix_world = M
        self.col.objects.link(ob)
        st = {"fill": None, "shade": True, "inside": "d", "shadow": True}
        st.update(style or {})
        self.solids.append((ob, st))
        return ob

    def lathe(self, name, profile, seg=96, M=None, style=None, smooth_profile=False, flat=False):
        """Spin a profile of (radius, height) points round the z axis. A radius of 0 closes the
        surface on the axis. Sharp corners in the profile become visible edge lines. With a small
        seg and flat=True the result is a many-sided block (seg=6: a hexagonal stone lantern)."""
        if smooth_profile:
            profile = catmull(profile, per=8)
        bm = bmesh.new()
        rings = []
        profile = list(profile)
        # a profile that ends where it began (a ring, such as a collar) is closed without a seam
        loop = len(profile) > 3 and profile[0][0] > 1e-9 and math.dist(profile[0], profile[-1]) < 1e-9
        if loop:
            profile = profile[:-1]
        for r, z in profile:
            if r <= 1e-9:
                rings.append([bm.verts.new((0, 0, z))])
            else:
                rings.append([bm.verts.new((r * math.cos(2 * math.pi * i / seg), r * math.sin(2 * math.pi * i / seg), z))
                              for i in range(seg)])
        for a, b in zip(rings, rings[1:] + (rings[:1] if loop else [])):
            for i in range(seg):
                j = (i + 1) % seg
                if len(a) == 1 and len(b) == 1:
                    continue
                if len(a) == 1:
                    bm.faces.new((a[0], b[j], b[i]))
                elif len(b) == 1:
                    bm.faces.new((a[i], a[j], b[0]))
                else:
                    bm.faces.new((a[i], a[j], b[j], b[i]))
        return self._obj(name, bm, style, M, smooth=not flat)

    def tube(self, name, path, radius, seg=20, caps=True, style=None, M=None, squash=1.0):
        """A tube along a 3D path. radius is one number or one per path point. squash flattens
        the cross-section (for straps)."""
        P = [Vector(p) for p in path]
        R = radius if isinstance(radius, (list, tuple)) else [radius] * len(P)
        bm = bmesh.new()
        rings = []
        up = Vector((0, 0, 1))
        prev_n = None
        for i, p in enumerate(P):
            t = (P[min(i + 1, len(P) - 1)] - P[max(i - 1, 0)]).normalized()
            if prev_n is None:
                a = up if abs(t.dot(up)) < 0.9 else Vector((1, 0, 0))
                nrm = (a - t * a.dot(t)).normalized()
            else:
                nrm = (prev_n - t * prev_n.dot(t)).normalized()
            prev_n = nrm
            b = t.cross(nrm)
            rings.append([bm.verts.new(p + (nrm * math.cos(2 * math.pi * k / seg) * squash
                                            + b * math.sin(2 * math.pi * k / seg)) * R[i]) for k in range(seg)])
        for a, b in zip(rings, rings[1:]):
            for k in range(seg):
                bm.faces.new((a[k], a[(k + 1) % seg], b[(k + 1) % seg], b[k]))
        if caps:
            bm.faces.new(rings[0][::-1])
            bm.faces.new(rings[-1])
        return self._obj(name, bm, style, M)

    def prism(self, name, plan, z0, z1, style=None, M=None):
        """A plan outline (x, y points) extruded from z0 to z1. Flat faces, sharp edges."""
        bm = bmesh.new()
        lo = [bm.verts.new((x, y, z0)) for x, y in plan]
        hi = [bm.verts.new((x, y, z1(x, y) if callable(z1) else z1)) for x, y in plan]
        m = len(plan)
        for i in range(m):
            bm.faces.new((lo[i], lo[(i + 1) % m], hi[(i + 1) % m], hi[i]))
        bm.faces.new(hi)
        bm.faces.new(lo[::-1])
        return self._obj(name, bm, style, M, smooth=False)

    def box(self, name, size, center=(0, 0, 0), style=None, M=None):
        sx, sy, sz = (s / 2 for s in size)
        cx, cy, cz = center
        return self.prism(name, [(cx - sx, cy - sy), (cx + sx, cy - sy), (cx + sx, cy + sy), (cx - sx, cy + sy)],
                          cz - sz, cz + sz, style, M)

    def ball(self, name, center=(0, 0, 0), r=1.0, scale=(1, 1, 1), seg=64, style=None, M=None):
        prof = [(r * math.sin(math.pi * i / (seg // 2)), -r * math.cos(math.pi * i / (seg // 2))) for i in range(seg // 2 + 1)]
        prof[0], prof[-1] = (0, -r), (0, r)
        T = move(*center) @ Matrix.Diagonal((*scale, 1))
        return self.lathe(name, prof, seg=seg, M=(M @ T) if M is not None else T, style=style)

    def boolean(self, a, b, op="DIFFERENCE"):
        """Cut object b out of object a (or UNION / INTERSECT). b is removed from the scene."""
        mod = a.modifiers.new("bool", "BOOLEAN")
        mod.operation, mod.object, mod.solver = op, b, "EXACT"
        bpy.context.view_layer.objects.active = a
        bpy.ops.object.modifier_apply(modifier=mod.name)
        self.solids = [(o, s) for o, s in self.solids if o is not b]
        bpy.data.objects.remove(b)
        return a

    def blend(self, name, parts, voxel=0.12, smooth=8, style=None, keep_volume=True):
        """Fuse several solids into one skin with soft joins, for figurines and anything moulded
        or carved in one piece (a cat's limbs and body, a handle growing out of a pot). The parts
        are merged on a fine grid (voxel = grid step in scene units; smaller is finer and slower)
        and the result is relaxed `smooth` times, which rounds every seam into a fillet. More
        smoothing gives softer joins and blunter detail. Parts keep nothing of their own style;
        the fused solid takes `style`. Paint details on it afterwards through snap()."""
        keep = [ob for ob, _ in self.solids if ob not in parts]
        self.solids = [(o, s) for o, s in self.solids if o not in parts]
        bpy.ops.object.select_all(action="DESELECT")
        for ob in parts:
            ob.select_set(True)
        bpy.context.view_layer.objects.active = parts[0]
        if len(parts) > 1:
            bpy.ops.object.join()
        ob = bpy.context.view_layer.objects.active
        ob.name = name
        bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
        m = ob.modifiers.new("remesh", "REMESH")
        m.mode, m.voxel_size, m.adaptivity = "VOXEL", voxel, 0.0
        bpy.ops.object.modifier_apply(modifier=m.name)
        if smooth:
            before = sum(p.area for p in ob.data.polygons)
            m = ob.modifiers.new("smooth", "LAPLACIANSMOOTH")
            m.iterations, m.lambda_factor, m.lambda_border = smooth, 1.0, 0.0
            m.use_volume_preserve = keep_volume
            bpy.ops.object.modifier_apply(modifier=m.name)
        for p in ob.data.polygons:
            p.use_smooth = True
        st = {"fill": None, "shade": True, "inside": "d", "shadow": True}
        st.update(style or {})
        self.solids.append((ob, st))
        return ob

    def snap(self, ob, surf, reach=None):
        """A surface map that lands on the real skin of `ob` (for example a blended figure):
        surf gives a rough position and outward direction, as from ellipsoid(); the point is
        dropped onto ob along that direction from outside."""
        dg = bpy.context.evaluated_depsgraph_get()
        inv = ob.matrix_world.inverted()
        far = reach or max(ob.dimensions) * 0.6
        def on(u, v):
            p, nm = surf(u, v)
            p, nm = Vector(p), Vector(nm).normalized()
            hit, loc, normal, _ = ob.ray_cast(inv @ (p + nm * far), inv.to_3x3() @ (-nm), distance=far * 3, depsgraph=dg)
            if not hit:
                hit, loc, normal, _ = ob.closest_point_on_mesh(inv @ p, depsgraph=dg)
            return ob.matrix_world @ loc, (ob.matrix_world.to_3x3() @ normal).normalized()
        return on

    # ------------------------------------------------------------------ decals
    def lines(self, name, polylines, weight="d", M=None):
        """Loose lines in space (already lifted off the surface by the caller, see lift())."""
        bm = bmesh.new()
        for pl in polylines:
            vs = [bm.verts.new(p) for p in pl]
            for a, b in zip(vs, vs[1:]):
                bm.edges.new((a, b))
        me = bpy.data.meshes.new(name)
        bm.to_mesh(me)
        bm.free()
        ob = bpy.data.objects.new(name, me)
        if M is not None:
            ob.matrix_world = M
        self.col.objects.link(ob)
        for v in me.vertices:
            self.decal_pts.append((ob.matrix_world @ v.co, weight))
        return ob

    def patch(self, name, pts, style=None, M=None):
        """A small flat filled shape (an eye, a painted mark): a polygon of 3D points."""
        bm = bmesh.new()
        bm.faces.new([bm.verts.new(p) for p in pts])
        st = {"fill": "k", "shade": False, "shadow": False, "outline": False}
        st.update(style or {})
        return self._obj(name, bm, st, M, smooth=False)

    def surf_lines(self, name, surf, polylines, weight="d", lift_by=None):
        """Lines painted on a surface. surf(u, v) -> (point, normal); polylines are in (u, v)."""
        e = lift_by if lift_by is not None else self.eps
        out = []
        for pl in polylines:
            out.append([tuple(Vector(p) + Vector(nm).normalized() * e) for p, nm in (surf(u, v) for u, v in pl)])
        return self.lines(name, out, weight)

    def surf_patch(self, name, surf, outline, style=None, rings=4, edge=None, lift_by=None):
        """A filled shape painted on a curved surface: outline is a closed list of (u, v) points.
        edge = line weight for an outline round it (None for no outline)."""
        e = lift_by if lift_by is not None else self.eps
        cu = sum(u for u, v in outline) / len(outline)
        cv = sum(v for u, v in outline) / len(outline)
        def P(u, v):
            p, nm = surf(u, v)
            return Vector(p) + Vector(nm).normalized() * e
        bm = bmesh.new()
        c = bm.verts.new(P(cu, cv))
        prev = None
        m = len(outline)
        for k in range(1, rings + 1):
            f = k / rings
            ring = [bm.verts.new(P(cu + (u - cu) * f, cv + (v - cv) * f)) for u, v in outline]
            for i in range(m):
                j = (i + 1) % m
                if prev is None:
                    bm.faces.new((c, ring[i], ring[j]))
                else:
                    bm.faces.new((prev[i], ring[i], ring[j], prev[j]))
            prev = ring
        st = {"fill": "k", "shade": False, "shadow": False, "outline": False, "inside": None}
        st.update(style or {})
        ob = self._obj(name, bm, st, None, smooth=True)
        if edge:
            self.surf_lines(name + "_edge", surf, [list(outline) + [outline[0]]], edge, lift_by=e * 1.5)
        return ob

    def surf_shapes(self, name, surf, outlines, style=None, edge=None, lift_by=None, step=0.25):
        """Filled shapes with holes, painted on a surface: outlines is a list of closed (u, v)
        polylines in which inner loops are holes, as glyphs() gives for a character. `step` is
        the longest stretch of outline, in (u, v) units, left unsplit, so the fill hugs a curved
        surface. edge = line weight for the outlines (None for none)."""
        e = lift_by if lift_by is not None else self.eps
        bm = bmesh.new()
        dense = []
        for pl in outlines:
            pts = list(pl[:-1]) if pl[0] == pl[-1] else list(pl)
            out = []
            for a, b in zip(pts, pts[1:] + pts[:1]):
                k = max(1, int(math.dist(a, b) / step))
                out.extend((a[0] + (b[0] - a[0]) * i / k, a[1] + (b[1] - a[1]) * i / k) for i in range(k))
            dense.append(out)
            vs = []
            for u, v in out:
                p, nm = surf(u, v)
                vs.append(bm.verts.new(Vector(p) + Vector(nm).normalized() * e))
            for a, b in zip(vs, vs[1:] + vs[:1]):
                bm.edges.new((a, b))
        bmesh.ops.triangle_fill(bm, use_beauty=True, use_dissolve=False, edges=bm.edges[:])
        st = {"fill": "k", "shade": False, "shadow": False, "outline": False, "inside": None}
        st.update(style or {})
        ob = self._obj(name, bm, st, None, smooth=False)
        if edge:
            self.surf_lines(name + "_edge", surf, [pl + [pl[0]] for pl in dense], edge, lift_by=e * 1.5)
        return ob

    # ------------------------------------------------------------------ rendering
    def _camera(self, az, el):
        a, e = math.radians(az), math.radians(el)
        fwd = Vector((-math.sin(a) * math.cos(e), math.cos(a) * math.cos(e), -math.sin(e)))   # az 0: looking along +y
        right = fwd.cross(Vector((0, 0, 1))).normalized()
        up = right.cross(fwd).normalized()
        return right, up, fwd

    def _lineart(self, cam, flags, crease=140):
        bpy.ops.object.select_all(action="DESELECT")
        bpy.ops.object.grease_pencil_add(type="LINEART_SCENE")
        gp = bpy.context.object
        m = gp.modifiers[0]
        for k in ("use_contour", "use_loose", "use_crease", "use_material", "use_edge_mark", "use_intersection",
                  "use_light_contour", "use_shadow"):
            setattr(m, k, k in flags)
        m.crease_threshold = math.radians(crease)
        m.use_crease_on_smooth = True
        m.use_crease_on_sharp = True
        m.use_custom_camera = True
        m.source_camera = cam
        m.chaining_image_threshold = 0.001
        m.use_fuzzy_intersections = False
        m.use_edge_overlap = False
        m.use_image_boundary_trimming = False
        m.overscan = 0.1
        m.smooth_tolerance = 0.0
        m.split_angle = math.radians(40)
        bpy.context.view_layer.objects.active = gp
        bpy.ops.object.modifier_apply(modifier=m.name)
        out = []
        for lay in gp.data.layers:
            for fr in lay.frames:
                for s in fr.drawing.strokes:
                    out.append([gp.matrix_world @ p.position for p in s.points])
        bpy.data.objects.remove(gp)
        return out

    def render(self, slug, title, az=25, el=28, canvas="square", margin=16, light=(-0.72, 0.38, -0.58),
               shade_at=-0.12, ground=None, crease=140, flip_x=False, shadow_len=0.3):
        """Returns a kit Drawing. az/el: where the viewer stands (degrees round the object, degrees
        above the horizon). light: direction toward the light in camera terms (right, up, away)."""
        right, up, fwd = self._camera(az, el)
        dg = bpy.context.evaluated_depsgraph_get()
        # ---- gather triangles
        tris, nrms, ids, styles = [], [], [], []
        allpts = []
        for k, (ob, st) in enumerate(self.solids):
            ev = ob.evaluated_get(dg)
            me = ev.to_mesh()
            me.calc_loop_triangles()
            W = ob.matrix_world
            N = W.to_3x3().inverted().transposed()
            co = np.array([W @ v.co for v in me.vertices])
            vn = np.array([(N @ v.normal).normalized() for v in me.vertices])
            for t in me.loop_triangles:
                vi = list(t.vertices)
                tris.append(co[vi])
                fn = np.array((N @ t.normal).normalized())
                nrms.append(vn[vi] if t.use_smooth else np.array([fn, fn, fn]))
                ids.append(k)
            styles.append(st)
            if st.get("outline", True):
                allpts.append(co)
            ev.to_mesh_clear()
        tris, nrms, ids = np.array(tris), np.array(nrms), np.array(ids)
        R, U, F = (np.array(v) for v in (right, up, fwd))
        P = np.concatenate(allpts + ([np.array([tuple(p) for p, _ in self.decal_pts])] if self.decal_pts else []))
        px, py = P @ R, P @ U
        W_, H_ = STYLE["canvas"][canvas]
        k = min((W_ - 2 * margin) / (px.max() - px.min()), (H_ - 2 * margin) / (py.max() - py.min()))
        ox = W_ / 2 - k * (px.max() + px.min()) / 2
        oy = H_ / 2 + k * (py.max() + py.min()) / 2
        self.size = max(px.max() - px.min(), py.max() - py.min())
        sgn = -1 if flip_x else 1

        def proj(p):
            p = np.asarray(p)
            x = ox + k * (p @ R)
            return np.stack([x if sgn > 0 else W_ - x, oy - k * (p @ U), p @ F], axis=-1)

        # ---- camera for Line Art (orthographic, same direction)
        cd = bpy.data.cameras.new("cam")
        cd.type, cd.ortho_scale = "ORTHO", self.size * 1.6
        cd.clip_start, cd.clip_end = 0.01, self.size * 40
        cam = bpy.data.objects.new("cam", cd)
        centre = Vector(P.mean(axis=0))
        cam.location = centre - fwd * self.size * 10
        cam.rotation_euler = (-fwd).to_track_quat("Z", "Y").to_euler()
        self.col.objects.link(cam)
        bpy.context.scene.camera = cam
        bpy.context.scene.render.resolution_x = bpy.context.scene.render.resolution_y = 2000
        hidden = [ob for ob, st in self.solids if not st.get("outline", True)]
        passes = []
        for ob in hidden:
            ob.hide_render = True
        # patches take part in occlusion of nothing and get no outline: hide them from Line Art
        for ob in hidden:
            ob.hide_set(True) if ob.name in bpy.context.view_layer.objects else None
        contour = self._lineart(cam, {"use_contour"}, crease)
        # a solid with style {"contour": "d"|"f"} draws its own outlines at that lighter weight
        # (many small parts, such as rice grains, would otherwise all take the heavy outline)
        light_obs = {}
        for ob, st in self.solids:
            if st.get("contour") and st.get("outline", True):
                light_obs.setdefault(st["contour"], []).append(ob)
        for cw, obs in light_obs.items():
            vs = [ob.matrix_world @ v.co for ob in obs for v in ob.data.vertices]
            kdl = kdtree.KDTree(len(vs))
            for i, v in enumerate(vs):
                kdl.insert(v, i)
            kdl.balance()
            reach = 0.06
            keep, thin = [], []
            for stroke in contour:
                near = sum(1 for p in stroke if kdl.find(p)[2] < reach)
                (thin if near >= 0.8 * len(stroke) else keep).append(stroke)
            contour = keep
            passes.append((cw, thin))
        passes.append(("l", contour))
        passes.append(("d", self._lineart(cam, {"use_crease", "use_intersection"}, crease)))
        loose = self._lineart(cam, {"use_loose"}, crease)
        for ob in hidden:
            ob.hide_set(False)
        kd = kdtree.KDTree(max(1, len(self.decal_pts)))
        for i, (p, w) in enumerate(self.decal_pts):
            kd.insert(p, i)
        kd.balance()
        by_w = {}
        for s in loose:
            w = self.decal_pts[kd.find(s[len(s) // 2])[1]][1] if self.decal_pts else "d"
            by_w.setdefault(w, []).append(s)
        for w, ss in by_w.items():
            passes.append((w, ss))

        # ---- shading renderer
        Wp, Hp = W_ * SS, H_ * SS
        zbuf = np.full((Hp, Wp), np.inf)
        idb = np.full((Hp, Wp), -1, dtype=np.int32)
        nlb = np.zeros((Hp, Wp))
        backb = np.zeros((Hp, Wp), dtype=bool)
        Lw = -(R * light[0] * sgn + U * light[1] + F * light[2])
        Lw = -Lw / np.linalg.norm(Lw)
        Lw = (R * light[0] * sgn + U * light[1] + F * light[2])
        Lw = Lw / np.linalg.norm(Lw)

        def raster(T3, per_px):
            S = proj(T3)
            S[..., 0] *= SS
            S[..., 1] *= SS
            for t in range(len(S)):
                (x0, y0, z0), (x1, y1, z1), (x2, y2, z2) = S[t]
                xa, xb = int(max(0, math.floor(min(x0, x1, x2)))), int(min(Wp - 1, math.ceil(max(x0, x1, x2))))
                ya, yb = int(max(0, math.floor(min(y0, y1, y2)))), int(min(Hp - 1, math.ceil(max(y0, y1, y2))))
                if xa > xb or ya > yb:
                    continue
                den = (y1 - y2) * (x0 - x2) + (x2 - x1) * (y0 - y2)
                if abs(den) < 1e-12:
                    continue
                gx, gy = np.meshgrid(np.arange(xa, xb + 1) + 0.5, np.arange(ya, yb + 1) + 0.5)
                w0 = ((y1 - y2) * (gx - x2) + (x2 - x1) * (gy - y2)) / den
                w1 = ((y2 - y0) * (gx - x2) + (x0 - x2) * (gy - y2)) / den
                w2 = 1 - w0 - w1
                inside = (w0 >= -1e-6) & (w1 >= -1e-6) & (w2 >= -1e-6)
                if not inside.any():
                    continue
                per_px(t, slice(ya, yb + 1), slice(xa, xb + 1), inside, w0, w1, w2, w0 * z0 + w1 * z1 + w2 * z2)

        face_n = np.cross(tris[:, 1] - tris[:, 0], tris[:, 2] - tris[:, 0])
        back = (face_n @ F) > 0                       # geometric normal points away from the viewer
        nl_v = nrms @ Lw                              # per-vertex n.L

        def px_main(t, ys, xs, inside, w0, w1, w2, z):
            zb = zbuf[ys, xs]
            win = inside & (z < zb)
            if not win.any():
                return
            zb[win] = z[win]
            idb[ys, xs][win] = ids[t]
            v = w0 * nl_v[t, 0] + w1 * nl_v[t, 1] + w2 * nl_v[t, 2]
            nlb[ys, xs][win] = (-v if back[t] else v)[win]
            backb[ys, xs][win] = back[t]
        raster(tris, px_main)

        # shadow on the ground: flatten every shadow-casting triangle onto the ground plane along the light
        shadow = np.zeros((Hp, Wp), dtype=bool)
        if ground is not None and Lw[2] > 1e-3:
            cast = np.array([styles[i]["shadow"] for i in ids])
            T = tris[cast].copy()
            Ls = Lw * np.array([shadow_len, shadow_len, 1.0])        # a higher sun for the shadow keeps it short
            tpar = (T[..., 2] - ground) / Ls[2]
            T = T - tpar[..., None] * Ls
            def px_sh(t, ys, xs, inside, *_):
                shadow[ys, xs] |= inside
            raster(T, px_sh)
            shadow &= idb < 0
            # a thin strip of shadow (under a rod or a string) hatches as a row of ruler ticks: drop it
            shadow = morphology.binary_opening(shadow, morphology.disk(int(3.2 * SS)))

        fill = np.array([{"k": 1, "hl": 2, "hd": 3, "hx": 4, "st": 5}.get(st["fill"], 0) for st in styles] + [0])[idb]
        shade_on = np.array([st["shade"] for st in styles] + [False])[idb]
        inside_kind = np.array([{"d": 3, "l": 2, "x": 4, None: 0, "k": 1}[st["inside"]] for st in styles] + [0])[idb]
        vis = idb >= 0
        cls = np.zeros((Hp, Wp), dtype=np.int8)                 # 0 paper 1 black 2 light 3 dark 4 cross 5 stipple 6 ground shadow
        cls[vis] = fill[vis]
        inner = vis & backb & (inside_kind > 0) & (cls != 1)
        cls[inner] = inside_kind[inner]
        dark_side = vis & shade_on & ~inner & (nlb < shade_at)
        cls[dark_side & (cls == 0)] = 2
        cls[dark_side & (fill == 2)] = 3
        cls[shadow] = 6                                         # the ground's own pattern, never the object's

        d = Drawing(slug, title, canvas=canvas)
        frame = d.clip(f"M0,0 H{W_} V{H_} H0 Z")

        def regions(mask, kind, min_area=10.0, open_r=1.2):
            if open_r:
                mask = morphology.binary_opening(mask, morphology.disk(int(open_r * SS)))
            mask = morphology.remove_small_objects(mask, int(min_area * SS * SS))
            mask = morphology.remove_small_holes(mask, int(4 * SS * SS))
            if not mask.any():
                return
            pad = np.pad(mask, 1).astype(float)
            parts = []
            for c in measure.find_contours(pad, 0.5):
                c = measure.approximate_polygon(c, 0.5)
                if len(c) < 4:
                    continue
                parts.append("M" + " L".join(f"{n((x - 1) / SS)},{n((y - 1) / SS)}" for y, x in c[:-1]) + " Z")
            if parts:
                d.path(" ".join(parts), kind, clip=frame, fill_rule="evenodd")

        d.note("shading")
        regions(cls == 2, "hl", open_r=2.0)
        regions(cls == 3, "hd")
        regions(cls == 4, "hx")
        regions(cls == 6, "hg", open_r=2.0)
        regions(cls == 5, "st", open_r=0)
        regions(cls == 1, "k", min_area=0.6, open_r=0)

        # ---- lines
        def simplify(pts, eps):
            if len(pts) < 3:
                return pts
            a, b = np.array(pts[0]), np.array(pts[-1])
            ab = b - a
            L = np.linalg.norm(ab)
            arr = np.array(pts[1:-1])
            if L < 1e-9:
                dist = np.linalg.norm(arr - a, axis=1)
            else:
                dist = np.abs(ab[0] * (arr[:, 1] - a[1]) - ab[1] * (arr[:, 0] - a[0])) / L
            i = int(dist.argmax())
            if dist[i] <= eps:
                return [pts[0], pts[-1]]
            return simplify(pts[:i + 2], eps)[:-1] + simplify(pts[i + 1:], eps)

        order = {"f": 0, "d": 1, "l": 2}
        for w, strokes in sorted(passes, key=lambda p: order.get(p[0], 1)):
            segs = []
            for s in strokes:
                q = proj(np.array([tuple(p) for p in s]))[:, :2]
                pts = simplify([tuple(v) for v in q], 0.06)
                if len(pts) < 2:
                    continue
                length = sum(math.dist(a, b) for a, b in zip(pts, pts[1:]))
                if length < 0.5:
                    continue
                segs.append("M" + " L".join(f"{n(x)},{n(y)}" for x, y in pts))
            if segs:
                d.note({"l": "outlines", "d": "edges and joins", "f": "fine detail"}.get(w, w))
                d.path(" ".join(segs), w, clip=frame)
        bpy.data.objects.remove(cam)
        return d


def ellipsoid(center, radii, M=None):
    """Surface map for an ellipsoid: (u, v) = (degrees round from the front, degrees up from the
    equator). The front is the side facing -y."""
    cx, cy, cz = center
    rx, ry, rz = radii
    def surf(u, v):
        a, b = math.radians(u), math.radians(v)
        d = (math.cos(b) * math.sin(a), -math.cos(b) * math.cos(a), math.sin(b))
        p = Vector((cx + rx * d[0], cy + ry * d[1], cz + rz * d[2]))
        nm = Vector((d[0] / rx, d[1] / ry, d[2] / rz))
        if M is not None:
            p, nm = M @ p, M.to_3x3() @ nm
        return p, nm
    return surf


def plane(origin, ux, uy):
    """Surface map for a flat face: (u, v) are distances along ux and uy from origin."""
    o, a, b = Vector(origin), Vector(ux).normalized(), Vector(uy).normalized()
    nm = a.cross(b)
    def surf(u, v):
        return o + a * u + b * v, nm
    return surf


def circle2d(cu, cv, ru, rv=None, k=28, turn=0.0):
    rv = ru if rv is None else rv
    c, s = math.cos(math.radians(turn)), math.sin(math.radians(turn))
    return [(cu + ru * math.cos(2 * math.pi * i / k) * c - rv * math.sin(2 * math.pi * i / k) * s,
             cv + ru * math.cos(2 * math.pi * i / k) * s + rv * math.sin(2 * math.pi * i / k) * c) for i in range(k)]


def glyphs(text, size, vertical=False, gap=0.08, steps=6):
    """Outlines of characters from the label font, as closed 2D polylines (x right, y up), for
    writing that is part of an object (福 on a だるま). Centred on the origin. vertical=True stacks
    the characters top to bottom. Paint them with surf_lines, or on a flat face with lines()."""
    from fontTools.pens.recordingPen import DecomposingRecordingPen
    from kit import _font
    gs, cmap, upm = _font()
    k = size / upm
    out = []
    m = len(text)
    for i, ch in enumerate(text):
        pen = DecomposingRecordingPen(gs)
        g = gs[cmap[ord(ch)]]
        g.draw(pen)
        step = size * (1 + gap)
        ox, oy = ((0.0, (m - 1) / 2 * step - i * step) if vertical else ((i - (m - 1) / 2) * step, 0.0))
        cur, start = None, None
        def P(q):
            return (ox + (q[0] - g.width / 2) * k, oy + (q[1] - upm * 0.38) * k)
        for op, a in pen.value:
            if op == "moveTo":
                cur = [P(a[0])]
                last = a[0]
            elif op == "lineTo":
                cur.append(P(a[0]))
                last = a[0]
            elif op in ("curveTo", "qCurveTo"):
                pts = [last] + list(a)
                if op == "qCurveTo" and len(pts) == 3:
                    f = lambda u: tuple((1 - u) ** 2 * pts[0][j] + 2 * u * (1 - u) * pts[1][j] + u * u * pts[2][j] for j in (0, 1))
                elif len(pts) == 4:
                    f = lambda u: tuple((1 - u) ** 3 * pts[0][j] + 3 * u * (1 - u) ** 2 * pts[1][j] + 3 * u * u * (1 - u) * pts[2][j]
                                        + u ** 3 * pts[3][j] for j in (0, 1))
                else:
                    f = None
                if f:
                    cur.extend(P(f(s / steps)) for s in range(1, steps + 1))
                else:
                    cur.extend(P(q) for q in a)
                last = a[-1]
            elif op in ("closePath", "endPath"):
                if cur and len(cur) > 2:
                    out.append(cur + [cur[0]])
                cur = None
    return out


def lift(p, normal, eps):
    """Move a surface point a hair along the surface normal, so a decal sits just above the surface."""
    return tuple(Vector(p) + Vector(normal).normalized() * eps)


def save(d, slug, png=None):
    """Write the drawing to the svg/ folder beside the scene script's blender/ folder: a scene in
    illustrations/blender/ writes illustrations/svg/<slug>.svg."""
    scene_dir = os.path.dirname(os.path.abspath(sys.argv[0]))
    out_dir = os.path.join(scene_dir, "..", "svg-blender" if os.path.isdir(os.path.join(scene_dir, "..", "svg-blender")) else "svg")
    out = os.path.join(out_dir, slug + ".svg")
    os.makedirs(out_dir, exist_ok=True)
    d.save(out)
    print("wrote", os.path.relpath(out))
    if png:
        import subprocess
        os.makedirs(png, exist_ok=True)
        subprocess.run(["rsvg-convert", "-w", "480", "-b", "white", out, "-o", os.path.join(png, slug + ".png")], check=True)
    return out
