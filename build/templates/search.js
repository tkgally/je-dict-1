/**
 * Home-page search for je-dict-1.
 *
 * Data (search-index.js):
 *   SEARCH_INDEX.japanese / romaji / english / forms / variants — key -> numeric id or [ids]
 *   SEARCH_INDEX.shapes — old kanji shape -> the shape headwords use
 *   SEARCH_ENTRIES[num] = [id, headword (furigana notation), reading, gloss, pos, tier b/c/g]
 *
 * Query handling:
 *   - Japanese text: exact headword/reading, then the other spellings stored with
 *     the entries (variants: 身体 for 体, 可成 for かなり), then conjugated forms,
 *     then spellings that follow from a headword by rule, then prefix and substring
 *     matches. Katakana input is also tried as hiragana.
 *   - Spellings by rule (no index data; see spellingMatch and rewrites below):
 *       kana for kanji            ため息, けん制, 友だち   -> 溜息, 牽制, 友達
 *       okurigana longer/shorter  取扱い, 行なう, 入口     -> 取り扱い, 行う, 入り口
 *       old kanji shapes          驛, 假名, 龍             -> 駅, 仮名, 竜
 *       々 written out or in      謎謎, 明々後日           -> 謎々, 明明後日
 *       御 for お/ご, ずる for じる  御馳走, 感ずる          -> ご馳走, 感じる
 *       katakana variants         ウィルス, コンピュータ   -> ウイルス, コンピューター
 *       small kana, ー in kana    ねぇ, ねー               -> ねえ
 *     and, only when nothing above matched, a conjugated form in such a spelling
 *     (行なった, くり返した), then the query without a leading お/ご or a trailing
 *     particle (お通夜 -> 通夜, わずかに -> 僅か).
 *     The rules are tested by build/tests/test_search.py, which runs this file
 *     under Node; build/search_probe.py runs any query against the real index.
 *   - Latin text ("auto"): romaji and English are both searched and merged —
 *     romaji exact/prefix hits first, then English hits.
 *   - Romaji is normalized to the Hepburn used in the index: kunrei/nihon-shiki
 *     spellings (si, tu, hu, zi, ti, sya, tya, zya, jya...), macrons/circumflexes
 *     (ā ī ū ē ō → aa ii uu ee/ei ou/oo), "m" before b/p/m → n, and apostrophes,
 *     hyphens and spaces are dropped. Long vowels must otherwise be written out
 *     (toukyou); "nn" is left alone because it is ambiguous.
 *   - English: every query word must prefix-match an indexed gloss word of the
 *     entry (AND). Function words like "to" are ignored.
 *   Ranking: exact > form > prefix > substring; ties by tier (basic, core,
 *   general) then reading. Results are shown 50 at a time.
 */
(function() {
    'use strict';

    var PAGE_SIZE = 50;
    var TIER_NAMES = { b: 'basic', c: 'core', g: 'general' };
    var TIER_RANK = { b: 0, c: 1, g: 2 };
    // Keep in sync with ENGLISH_STOPWORDS in search_index_builder.py
    var STOPWORDS = { to: 1, a: 1, an: 1, the: 1, of: 1, or: 1, and: 1, 'in': 1, on: 1, be: 1, 'for': 1, 'with': 1, by: 1, at: 1 };

    // Rank buckets (lower is better)
    var RANK = { exact: 0, variant: 1, form: 2, spelling: 3, related: 4, prefix: 5, substring: 6,
                 enPhrase: 7, enWord: 8, enPrefix: 9 };

    var searchInput = document.getElementById('search-input');
    var searchButton = document.getElementById('search-button');
    var resultsSection = document.getElementById('results-section');
    var resultsHeading = document.getElementById('results-heading');
    var resultsList = document.getElementById('results-list');
    var showMoreButton = document.getElementById('show-more-button');

    var current = { results: [], shown: 0 };
    var keyCache = {};

    function keysOf(table) {
        if (!keyCache[table]) keyCache[table] = Object.keys(window.SEARCH_INDEX[table] || {});
        return keyCache[table];
    }

    function idList(value) {
        return Array.isArray(value) ? value : [value];
    }

    function getEntry(num) {
        var row = window.SEARCH_ENTRIES && window.SEARCH_ENTRIES[num];
        if (!row) return null;
        return { num: num, id: row[0], headword: row[1], reading: row[2], gloss: row[3], pos: row[4], tier: row[5] };
    }

    function dirRange(id) {
        var n = Math.floor(parseInt(id.slice(0, 5), 10) / 500) * 500;
        return ('00000' + n).slice(-5);
    }

    // Headword text is HTML-escaped at build time; only furigana braces are converted here.
    function rubyHtml(text) {
        return text.replace(/\{([^|{}]+)\|([^}]+)\}/g, '<ruby>$1<rp>(</rp><rt>$2</rt><rp>)</rp></ruby>');
    }

    function plainHeadword(text) {
        return text.replace(/\{([^|{}]+)\|([^}]+)\}/g, '$1');
    }

    function hasJapanese(text) {
        return /[぀-ゟ゠-ヿ一-龯㐀-䶿]/.test(text);
    }

    function katakanaToHiragana(text) {
        return text.replace(/[ァ-ヶ]/g, function(ch) {
            return String.fromCharCode(ch.charCodeAt(0) - 0x60);
        });
    }

    // ── Romaji normalization ────────────────────────────────────────────
    function normalizeRomaji(query) {
        var q = query.toLowerCase().replace(/['’\-\s]+/g, '');
        q = q.replace(/[āâ]/g, 'aa').replace(/[īî]/g, 'ii').replace(/[ūû]/g, 'uu');
        // ē/ō are ambiguous (ei/ee, ou/oo): expand into all spellings below
        q = q.replace(/[ēê]/g, 'E').replace(/[ōô]/g, 'O');
        q = q.replace(/sh?y([auo])/g, 'sh$1');       // sya/shya -> sha
        q = q.replace(/[tc]h?y([auo])/g, 'ch$1');    // tya/chya -> cha
        q = q.replace(/[zj]y([auo])/g, 'j$1');       // zya/jya -> ja
        q = q.replace(/dy([auo])/g, 'j$1');          // dya -> ja
        q = q.replace(/si/g, 'shi').replace(/zi/g, 'ji').replace(/ti/g, 'chi')
             .replace(/tu/g, 'tsu').replace(/hu/g, 'fu').replace(/du/g, 'zu').replace(/dzu/g, 'zu');
        q = q.replace(/m([bpm])/g, 'n$1');
        // Expand E -> ee|ei and O -> ou|oo (at most 3 ambiguous vowels are expanded)
        var variants = [''];
        var ambiguous = 0;
        for (var i = 0; i < q.length; i++) {
            var ch = q[i];
            var options = null;
            if ((ch === 'E' || ch === 'O') && ambiguous < 3) {
                options = ch === 'E' ? ['ee', 'ei'] : ['ou', 'oo'];
                ambiguous++;
            } else if (ch === 'E') {
                options = ['ee'];
            } else if (ch === 'O') {
                options = ['ou'];
            }
            var next = [];
            for (var v = 0; v < variants.length; v++) {
                if (options) {
                    for (var o = 0; o < options.length; o++) next.push(variants[v] + options[o]);
                } else {
                    next.push(variants[v] + ch);
                }
            }
            variants = next;
        }
        return variants;
    }

    // ── Matching ────────────────────────────────────────────────────────
    // hits: num -> { rank, form, kind }  (keeps the best rank per entry). `form` is the
    // typed string when it is not the headword or reading itself, and `kind` says how it
    // relates to the entry: 'form' (conjugated), 'spelling' (another spelling), 'related'.
    function addHit(hits, num, rank, form, kind) {
        var existing = hits[num];
        if (!existing || rank < existing.rank) {
            hits[num] = { rank: rank, form: form || '', kind: form ? (kind || 'form') : '' };
        }
    }

    // ── Spelling rules ──────────────────────────────────────────────────
    var KANA = '[ぁ-ゖー]';
    var KANJI_CHAR = /[一-龯㐀-䶿々〆]/;
    var tokenCache = {};
    var kanjiIndex = null;

    function escapeRegExp(text) {
        return text.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
    }

    // Headword in furigana notation -> [{b: '溜', r: 'ため'}, {k: 'り'}, ...], kana as hiragana.
    function headwordTokens(num) {
        if (tokenCache[num]) return tokenCache[num];
        var row = window.SEARCH_ENTRIES[num];
        var tokens = [];
        var text = row[1].replace(/[〜～]/g, '');
        var re = /\{([^|{}]+)\|([^}]+)\}|([^{]+)/g;
        var m;
        while ((m = re.exec(text)) !== null) {
            if (m[1] !== undefined) tokens.push({ b: m[1], r: katakanaToHiragana(m[2]) });
            else tokens.push({ k: katakanaToHiragana(m[3]) });
        }
        tokenCache[num] = tokens;
        return tokens;
    }

    // kanji -> [entry numbers whose headword contains it], built on the first kanji query
    function entriesWithKanji(ch) {
        if (!kanjiIndex) {
            kanjiIndex = {};
            Object.keys(window.SEARCH_ENTRIES).forEach(function(num) {
                var seen = {};
                var text = window.SEARCH_ENTRIES[num][1].replace(/\|[^}]*\}/g, '');
                for (var i = 0; i < text.length; i++) {
                    var c = text[i];
                    if (KANJI_CHAR.test(c) && !seen[c]) {
                        seen[c] = 1;
                        (kanjiIndex[c] = kanjiIndex[c] || []).push(num);
                    }
                }
            });
        }
        return kanjiIndex[ch] || [];
    }

    // Can `piece` (a stretch of the query) stand for the kanji group `base` read `reading`?
    // Returns 'kana' when it is the reading spelled out, 'kanji' when it keeps at least one
    // of the kanji: each kanji of the group is either written (with or without kana after
    // it) or replaced by kana, and the whole must read as the group does.
    //   溜|ため: ため           牽制|けんせい: けん制        行|おこな: 行な (行なう)
    //   取引|とりひき: 取り引き  並|なみ: 並み               引越|ひっこ: 引っ越
    function pieceMatches(base, reading, piece) {
        if (piece === reading) return 'kana';
        if (piece === base) return 'kanji';
        var structure = '^';
        for (var i = 0; i < base.length; i++) {
            structure += '(?:' + escapeRegExp(base[i]) + KANA + '*|' + KANA + '+)';
        }
        if (!new RegExp(structure + '$').test(piece)) return null;
        var asReading = '^';
        var hasKanji = false;
        for (var j = 0; j < piece.length; j++) {
            if (KANJI_CHAR.test(piece[j])) { asReading += KANA + '+?'; hasKanji = true; }
            else asReading += escapeRegExp(piece[j]);
        }
        if (!hasKanji) return null;
        return new RegExp(asReading + '$').test(reading) ? 'kanji' : null;
    }

    // Is `query` (kana as hiragana) another way of writing this headword? Kanji groups
    // may be written in kana, and okurigana after a written kanji may be shorter
    // (取り扱い -> 取扱い, 取扱) by up to two kana — except that a verb or adjective
    // keeps its last kana. Only tried for a query that is no headword itself (see
    // searchJapanese): 見る must not bring up 見える, nor お金 bring up 黄金.
    function spellingMatch(tokens, query, inflects) {
        // Okurigana at the very end may go altogether in a noun (届け -> 届, 取り扱い -> 取扱,
        // 見積もり -> 見積): one kana, or two when the query has two kanji or more, so that
        // a bare 大 does not pass for 大きさ or 大した.
        var kanjiCount = 0;
        for (var c = 0; c < query.length; c++) if (KANJI_CHAR.test(query[c])) kanjiCount++;
        var endDrop = inflects ? 0 : (kanjiCount >= 2 ? 2 : 1);
        function walk(ti, qi, afterKanji) {
            if (ti === tokens.length) return qi === query.length;
            var token = tokens[ti];
            if (token.k !== undefined) {
                var kana = token.k;
                if (query.substr(qi, kana.length) === kana && walk(ti + 1, qi + kana.length, false)) return true;
                if (!afterKanji) return false;
                var last = ti === tokens.length - 1;
                // at most two kana are dropped (締め切り -> 締切, 見積もり -> 見積), so that
                // 行 does not pass for 行ってきます
                for (var cut = 1; cut <= Math.min(kana.length, 2); cut++) {
                    var rest = kana.slice(cut);
                    if (last && rest.length === 0 && cut > endDrop) continue;
                    if (query.substr(qi, rest.length) === rest && walk(ti + 1, qi + rest.length, false)) return true;
                }
                return false;
            }
            var longest = Math.min(query.length - qi, token.b.length + token.r.length);
            for (var len = 1; len <= longest; len++) {
                var kind = pieceMatches(token.b, token.r, query.substr(qi, len));
                if (kind && walk(ti + 1, qi + len, kind === 'kanji')) return true;
            }
            return false;
        }
        return walk(0, 0, false);
    }

    function inflecting(row) {
        return /godan|ichidan|i-adjective/.test(row[4]) || /(する|ずる|じる)$/.test(row[2]);
    }

    // Entries whose headword the query spells by rule (the query must contain a kanji:
    // an all-kana query is the reading, which the index already holds).
    function searchSpellings(query, hits, shown) {
        var q = katakanaToHiragana(query).replace(/[〜～]/g, '');
        var rarest = null;
        for (var i = 0; i < q.length; i++) {
            if (!KANJI_CHAR.test(q[i])) continue;
            var list = entriesWithKanji(q[i]);
            if (rarest === null || list.length < rarest.length) rarest = list;
        }
        if (!rarest) return;
        rarest.forEach(function(num) {
            var row = window.SEARCH_ENTRIES[num];
            if (q.length > 2 * row[2].length + 2) return;
            if (spellingMatch(headwordTokens(num), q, inflecting(row))) {
                addHit(hits, num, RANK.spelling, shown, 'spelling');
            }
        });
    }

    // Conjugated forms typed in a spelling the forms table does not hold (行なった,
    // くり返した): the query, with each kanji standing for some kana, must read as one
    // of the entry's indexed kana forms, and its kanji must be the headword's, in order.
    var kanaFormsById = null;

    function kanaFormsOf(num) {
        if (!kanaFormsById) {
            kanaFormsById = {};
            var forms = window.SEARCH_INDEX.forms || {};
            Object.keys(forms).forEach(function(key) {
                if (!/^[ぁ-ゖー]+$/.test(key)) return;
                idList(forms[key]).forEach(function(id) {
                    (kanaFormsById[id] = kanaFormsById[id] || []).push(key);
                });
            });
        }
        return kanaFormsById[num] || [];
    }

    function searchFormSpellings(query, hits) {
        var q = katakanaToHiragana(query);
        var kanjiCount = 0;
        var rarest = null;
        for (var i = 0; i < q.length; i++) {
            if (!KANJI_CHAR.test(q[i])) continue;
            kanjiCount++;
            var list = entriesWithKanji(q[i]);
            if (rarest === null || list.length < rarest.length) rarest = list;
        }
        if (!rarest || kanjiCount === q.length) return;
        rarest.forEach(function(num) {
            var forms = kanaFormsOf(num);
            if (!forms.length) return;
            // Each kanji of the query stands for the reading its group has in the headword:
            // a beginning of it (行|おこな in 行なった) or all of it and one kana more
            // (落|お in 落した for 落とした).
            var groups = headwordTokens(num).filter(function(t) { return t.b !== undefined; });
            var g = 0;
            var pattern = '^';
            for (var j = 0; j < q.length; j++) {
                if (!KANJI_CHAR.test(q[j])) { pattern += escapeRegExp(q[j]); continue; }
                while (g < groups.length && groups[g].b.indexOf(q[j]) === -1) g++;
                if (g === groups.length) return;
                var group = groups[g];
                if (group.b.length > 1) {          // a longer group must be written whole
                    if (q.substr(j, group.b.length) !== group.b) return;
                    pattern += escapeRegExp(group.r) + KANA + '?';
                    j += group.b.length - 1;
                    g++;
                    continue;
                }
                var starts = [];
                for (var n = group.r.length; n >= 1; n--) starts.push(escapeRegExp(group.r.slice(0, n)));
                pattern += '(?:' + starts.join('|') + ')' + KANA + '?';
                g++;
            }
            var asReading = new RegExp(pattern + '$');
            for (var f = 0; f < forms.length; f++) {
                if (asReading.test(forms[f])) { addHit(hits, num, RANK.form, query, 'form'); return; }
            }
        });
    }

    var VOWEL_ROWS = [
        ['あ', 'あかさたなはまやらわがざだばぱぁゃ'], ['い', 'いきしちにひみりぎじぢびぴぃ'],
        ['う', 'うくすつぬふむゆるぐずづぶぷぅゅっ'], ['え', 'えけせてねへめれげぜでべぺぇ'],
        ['お', 'おこそとのほもよろをごぞどぼぽぉょ']
    ];

    // Other strings the same word may be typed as, each looked up like the query itself.
    function rewrites(query) {
        var index = window.SEARCH_INDEX;
        var out = [];
        function push(text) {
            if (text && text !== query && out.indexOf(text) === -1) out.push(text);
        }
        var shapes = index.shapes || {};
        var modern = query.replace(/[㐀-䶿一-龯豈-﫿]/g, function(ch) { return shapes[ch] || ch; });
        push(modern);
        [query, modern].forEach(function(q) {
            push(q.replace(/([一-龯㐀-䶿])々/g, '$1$1'));              // 謎々 -> 謎謎
            push(q.replace(/([一-龯㐀-䶿])\1/g, '$1々'));              // 謎謎 -> 謎々
            if (q[0] === '御' && q.length > 1) { push('ご' + q.slice(1)); push('お' + q.slice(1)); }
            if (/[ごお]/.test(q[0]) && q.length > 1 && KANJI_CHAR.test(q[1])) push('御' + q.slice(1));
            push(q.replace(/ずる$/, 'じる'));                           // 感ずる -> 感じる
            push(q.replace(/ウィ/g, 'ウイ').replace(/ウェ/g, 'ウエ').replace(/ウォ/g, 'ウオ'));
            push(q.replace(/ウイ/g, 'ウィ').replace(/ウエ/g, 'ウェ').replace(/ウオ/g, 'ウォ'));
            push(q.replace(/ヴァ/g, 'バ').replace(/ヴィ/g, 'ビ').replace(/ヴェ/g, 'ベ').replace(/ヴォ/g, 'ボ').replace(/ヴ/g, 'ブ'));
            if (/[ァ-ヶ]$/.test(q)) push(q + 'ー');                    // コンピュータ -> コンピューター
            if (/[ァ-ヶ]ー$/.test(q)) push(q.slice(0, -1));
            push(q.replace(/・/g, ''));
            // small vowel kana and ー in hiragana words: ねぇ, ねー -> ねえ
            var hira = katakanaToHiragana(q);
            push(hira.replace(/[ぁぃぅぇぉ]/g, function(ch) { return String.fromCharCode(ch.charCodeAt(0) + 1); }));
            if (/[ぁ-ゖ]ー/.test(hira)) {
                ['', 'う'].forEach(function(oRow) {
                    push(hira.replace(/([ぁ-ゖ])ー/g, function(all, prev) {
                        for (var r = 0; r < VOWEL_ROWS.length; r++) {
                            if (VOWEL_ROWS[r][1].indexOf(prev) !== -1) {
                                return prev + (r === 4 && oRow ? oRow : VOWEL_ROWS[r][0]);
                            }
                        }
                        return all;
                    }));
                });
            }
        });
        return out;
    }

    // Exact lookups of one string in the headword/reading, variant and form tables.
    function lookupExact(q, hits, shown) {
        var index = window.SEARCH_INDEX;
        var found = false;
        function each(table, rank, kind) {
            if (!table || table[q] === undefined) return;
            found = true;
            idList(table[q]).forEach(function(num) {
                addHit(hits, num, shown ? Math.max(rank, RANK.spelling) : rank, shown || (kind ? q : ''), shown ? 'spelling' : kind);
            });
        }
        each(index.japanese, RANK.exact, '');
        each(index.variants, RANK.variant, 'spelling');
        each(index.forms, RANK.form, 'form');
        return found;
    }

    function hasDirectHit(hits) {
        for (var num in hits) {
            if (hits[num].rank <= RANK.spelling) return true;
        }
        return false;
    }

    function searchJapanese(query, hits) {
        var index = window.SEARCH_INDEX;
        var variants = [query];
        var hira = katakanaToHiragana(query);
        if (hira !== query) variants.push(hira);

        variants.forEach(function(q) { lookupExact(q, hits, ''); });

        // The same word typed another way: rewritten strings, then spelling by rule
        var alternatives = rewrites(query);
        alternatives.forEach(function(q) {
            lookupExact(q, hits, query);
            var asHira = katakanaToHiragana(q);
            if (asHira !== q) lookupExact(asHira, hits, query);
        });
        [query].concat(alternatives).forEach(function(q) {
            if (index.japanese[q] === undefined && index.japanese[katakanaToHiragana(q)] === undefined) {
                searchSpellings(q, hits, query);
            }
        });

        // Nothing yet: a conjugated form in another spelling (行なった -> 行う)
        if (!hasDirectHit(hits)) searchFormSpellings(query, hits);

        // Still nothing: the word inside a longer string (お通夜 -> 通夜, わずかに -> 僅か)
        if (!hasDirectHit(hits) && query.length > 2) {
            var shorter = [];
            if (/^[おご御]/.test(query)) shorter.push(query.slice(1));
            if (/[にとなのもでをがはへ]$/.test(query)) shorter.push(query.slice(0, -1));
            shorter.forEach(function(q) {
                var found = {};
                lookupExact(q, found, query);
                lookupExact(katakanaToHiragana(q), found, query);
                rewrites(q).forEach(function(r) { lookupExact(r, found, query); });
                searchSpellings(q, found, query);
                Object.keys(found).forEach(function(num) { addHit(hits, num, RANK.related, query, 'related'); });
            });
        }
        keysOf('japanese').forEach(function(key) {
            for (var i = 0; i < variants.length; i++) {
                var q = variants[i];
                if (key === q) continue;
                if (key.indexOf(q) === 0) {
                    idList(index.japanese[key]).forEach(function(num) { addHit(hits, num, RANK.prefix); });
                } else if (key.indexOf(q) !== -1) {
                    idList(index.japanese[key]).forEach(function(num) { addHit(hits, num, RANK.substring); });
                }
            }
        });
    }

    function searchRomaji(query, hits) {
        var index = window.SEARCH_INDEX;
        var variants = normalizeRomaji(query);
        variants.forEach(function(q) {
            if (index.romaji[q] !== undefined) {
                idList(index.romaji[q]).forEach(function(num) { addHit(hits, num, RANK.exact); });
            }
        });
        keysOf('romaji').forEach(function(key) {
            for (var i = 0; i < variants.length; i++) {
                var q = variants[i];
                if (key !== q && key.indexOf(q) === 0) {
                    idList(index.romaji[key]).forEach(function(num) { addHit(hits, num, RANK.prefix); });
                }
            }
        });
    }

    function searchEnglish(query, hits) {
        var index = window.SEARCH_INDEX;
        var lower = query.toLowerCase();
        var words = lower.split(/[\s,;/]+/).map(function(w) {
            return w.replace(/^[()\[\]."'!?:]+|[()\[\]."'!?:]+$/g, '');
        }).filter(function(w) { return w.length > 0 && !STOPWORDS[w]; });
        if (words.length === 0) return;

        var perWord = {};   // num -> number of query words matched (AND)
        var exactAll = {};  // num -> true while every word matched a whole gloss word
        words.forEach(function(word) {
            var matched = {};
            keysOf('english').forEach(function(key) {
                if (key.indexOf(word) !== 0) return;
                idList(index.english[key]).forEach(function(num) {
                    if (!matched[num]) matched[num] = (key === word) ? 'exact' : 'prefix';
                    else if (key === word) matched[num] = 'exact';
                });
            });
            Object.keys(matched).forEach(function(num) {
                perWord[num] = (perWord[num] || 0) + 1;
                if (matched[num] === 'exact') {
                    if (exactAll[num] === undefined) exactAll[num] = true;
                } else {
                    exactAll[num] = false;
                }
            });
        });

        var phrase = lower.replace(/^to\s+/, '').trim();
        Object.keys(perWord).forEach(function(num) {
            if (perWord[num] !== words.length) return;   // AND: every word must match
            var rank = exactAll[num] ? RANK.enWord : RANK.enPrefix;
            var entry = getEntry(num);
            if (entry && exactAll[num]) {
                var phrases = entry.gloss.toLowerCase().split(/[,;]/);
                for (var i = 0; i < phrases.length; i++) {
                    if (phrases[i].replace(/^\s*to\s+/, '').trim() === phrase) { rank = RANK.enPhrase; break; }
                }
            }
            addHit(hits, num, rank);
        });
    }

    function performSearch(query, searchType) {
        if (!window.SEARCH_INDEX) return [];
        var hits = {};
        query = query.trim();
        if (query.normalize) query = query.normalize('NFKC');   // half-width kana, full-width letters

        if (searchType === 'auto') {
            searchType = hasJapanese(query) ? 'japanese' : 'latin';
        }
        if (searchType === 'japanese') {
            searchJapanese(query, hits);
        } else if (searchType === 'romaji') {
            searchRomaji(query, hits);
        } else if (searchType === 'english') {
            searchEnglish(query, hits);
        } else {
            searchRomaji(query, hits);
            searchEnglish(query, hits);
        }

        var results = [];
        Object.keys(hits).forEach(function(num) {
            var entry = getEntry(num);
            if (entry) results.push({ entry: entry, rank: hits[num].rank, form: hits[num].form, kind: hits[num].kind });
        });
        results.sort(function(a, b) {
            if (a.rank !== b.rank) return a.rank - b.rank;
            var tierDiff = (TIER_RANK[a.entry.tier] || 0) - (TIER_RANK[b.entry.tier] || 0);
            if (tierDiff !== 0) return tierDiff;
            return a.entry.reading.localeCompare(b.entry.reading, 'ja');
        });
        return results;
    }

    // ── Rendering ───────────────────────────────────────────────────────
    function escapeHtml(text) {
        return String(text).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
    }

    function renderResult(result) {
        var entry = result.entry;
        var tierName = TIER_NAMES[entry.tier] || 'general';
        var formNote = '';
        if (result.form) {
            var relation = result.kind === 'spelling' ? ': another spelling of '
                : result.kind === 'related' ? ': see ' : ': form of ';
            formNote = '<div class="result-form-note" lang="ja">' + escapeHtml(result.form) +
                '<span lang="en">' + relation + '</span>' + plainHeadword(entry.headword) + '</div>';
        }
        return '<a href="entries/' + dirRange(entry.id) + '/' + entry.id + '.html" class="result-item">' +
            formNote +
            '<div class="result-headword" lang="ja">' + rubyHtml(entry.headword) + '</div>' +
            '<div class="result-reading" lang="ja">' + entry.reading + '</div>' +
            '<div class="result-gloss">' + entry.gloss + '</div>' +
            '<div class="result-meta">' +
                (entry.pos ? '<span class="result-pos">' + entry.pos + '</span>' : '') +
                '<span class="badge tier-' + tierName + '">' + tierName + '</span>' +
            '</div>' +
        '</a>';
    }

    function showMore() {
        var next = current.results.slice(current.shown, current.shown + PAGE_SIZE);
        resultsList.insertAdjacentHTML('beforeend', next.map(renderResult).join(''));
        current.shown += next.length;
        if (showMoreButton) {
            var remaining = current.results.length - current.shown;
            showMoreButton.style.display = remaining > 0 ? '' : 'none';
            showMoreButton.textContent = 'Show more (' + remaining + ' remaining)';
        }
    }

    function displayResults(query, results) {
        resultsSection.style.display = 'block';
        var introSection = document.getElementById('intro-section');
        if (introSection) introSection.style.display = 'none';

        current = { results: results, shown: 0 };
        resultsList.innerHTML = '';
        if (results.length === 0) {
            resultsHeading.textContent = 'No results for "' + query + '"';
            resultsList.innerHTML = '<p class="no-results">' + (hasJapanese(query)
                ? 'Try the word in hiragana, or in its dictionary form (食べる rather than 食べられなかった).'
                : 'Try a different search term.') + '</p>';
            if (showMoreButton) showMoreButton.style.display = 'none';
        } else {
            resultsHeading.textContent = results.length + ' result' + (results.length === 1 ? '' : 's') + ' for "' + query + '"';
            showMore();
        }
    }

    function selectedType() {
        var checked = document.querySelector('input[name="search-type"]:checked');
        return checked ? checked.value : 'auto';
    }

    function handleSearch() {
        var query = searchInput.value.trim();
        if (!query) return;
        displayResults(query, performSearch(query, selectedType()));
    }

    // For build/search_probe.py and build/tests/test_search.py (run under Node)
    window.JE_DICT_SEARCH = { performSearch: performSearch, RANK: RANK };

    searchButton.addEventListener('click', handleSearch);
    searchInput.addEventListener('keypress', function(e) {
        if (e.key === 'Enter') handleSearch();
    });
    if (showMoreButton) showMoreButton.addEventListener('click', showMore);

    // Header search box on this page searches in place
    var headerSearchInput = document.getElementById('header-search-input');
    var headerSearchButton = document.getElementById('header-search-button');
    if (headerSearchInput && headerSearchButton) {
        var handleHeaderSearch = function() {
            var query = headerSearchInput.value.trim();
            if (!query) return;
            searchInput.value = query;
            displayResults(query, performSearch(query, 'auto'));
            headerSearchInput.value = '';
            if (resultsSection) resultsSection.scrollIntoView({ behavior: 'smooth', block: 'start' });
        };
        headerSearchButton.addEventListener('click', handleHeaderSearch);
        headerSearchInput.addEventListener('keypress', function(e) {
            if (e.key === 'Enter') handleHeaderSearch();
        });
    }

    // ?q=...&type=... (from the header search box on other pages)
    function handleUrlParams() {
        var params = new URLSearchParams(window.location.search);
        var query = params.get('q');
        var searchType = params.get('type') || 'auto';
        if (!query) return;

        searchInput.value = query;
        var radio = document.querySelector('input[name="search-type"][value="' + searchType + '"]');
        if (radio) radio.checked = true; else searchType = 'auto';
        displayResults(query, performSearch(query, searchType));

        if (window.history.replaceState) {
            window.history.replaceState({}, document.title, window.location.pathname);
        }
    }

    if (window.SEARCH_INDEX) {
        handleUrlParams();
    } else {
        var checkInterval = setInterval(function() {
            if (window.SEARCH_INDEX) {
                clearInterval(checkInterval);
                handleUrlParams();
            }
        }, 50);
        setTimeout(function() { clearInterval(checkInterval); }, 5000);
    }
})();
