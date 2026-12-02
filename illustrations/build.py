#!/usr/bin/env python3
"""Build every kit drawing: python3 illustrations/build.py [slug ...] [--png DIR]

Runs each script in illustrations/src/ and writes illustrations/svg/<slug>.svg.
With --dir NAME, works in illustrations/NAME/src and illustrations/NAME/svg instead
(for example --dir trial-2026-12-02, the frozen first trial).
With --png DIR, also renders each SVG to DIR/<slug>.png (480 px wide, white ground)
with rsvg-convert, so the result can be looked at. PNGs are never committed."""
import importlib.util, os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "kit"))


def main():
    args = sys.argv[1:]
    png = None
    if "--png" in args:
        i = args.index("--png")
        png = args[i + 1]
        del args[i:i + 2]
        os.makedirs(png, exist_ok=True)
    base = HERE
    if "--dir" in args:
        i = args.index("--dir")
        base = os.path.join(HERE, args[i + 1])
        del args[i:i + 2]
    src = os.path.join(base, "src")
    os.makedirs(os.path.join(base, "svg"), exist_ok=True)
    slugs = args or sorted(f[:-3] for f in os.listdir(src) if f.endswith(".py"))
    for slug in slugs:
        spec = importlib.util.spec_from_file_location(slug, os.path.join(src, slug + ".py"))
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        out = mod.draw().save(os.path.join(base, "svg", slug + ".svg"))
        print("wrote", os.path.relpath(out))
        if png:
            subprocess.run(["rsvg-convert", "-w", "480", "-b", "white", out, "-o", os.path.join(png, slug + ".png")], check=True)


if __name__ == "__main__":
    main()
