# dow4-units

Dawn of War 4 unit database — a static site targeting `dawn of war 4 units` (home), `dawn of war 4 ork roster` / faction unit queries, `dawn of war 4 build order`, and `dow 4 units stats`.

Live: https://dow4-units.395632882.workers.dev/

## Pages

| Path | Target keyword | Notes |
|---|---|---|
| `/` | dawn of war 4 units | 70-unit roster (filter + search), faction comparison (pick/win rates), cost at a glance, unit types table, grouping FAQ |
| `/space-marines/` | dawn of war 4 space marine units | 19 launch roster names + 18-row stat table (wikitactics), Patch 2 changes, 6 FAQ |
| `/orks/` | dawn of war 4 ork units / ork roster | 22 launch roster names + 20-row stat table, Patch 2 Ork nerfs/buffs, 6 FAQ |
| `/necrons/` | dawn of war 4 necron units | 15 units with Dominion costs + stat table, Patch 2 changes, 6 FAQ |
| `/adeptus-mechanicus/` | dawn of war 4 admech units | 14 launch roster names + 15-row stat table, Patch 1/2 changes, 5 FAQ |
| `/build-order/` | dawn of war 4 build order | Four post-Patch 2 step-by-step openers (OutputLag), 9 community openers (DoW4Builds), patch impact, matchups, rules, mistakes, FAQ |

## Data

Roster (18 Dec 2026) from:
- KING Art faction deep dives and Steam announcements
- Wargamer's unit roster (Apr 21, 2026)
- GameWatcher unit pages, MGN's units list

Numbers (costs, HP, build requirements, squad size) from:
- `dawnofwar4.wikitactics.com/units` community stat database (updated 21 Dec 2026), stored in `STATS` in `build.py`. Non-skirmish entries are labelled "Campaign only". No official KING Art stat sheet exists — do not invent numbers; label datamine figures.

Patch changes from official Steam announcements (app 2272360): Patch 1 (10 Dec), Patch 2 (17 Dec), development update (18 Dec), end-of-year message (22 Dec). Per-faction copy is in `PATCH_BY_FACTION`.

Build orders: OutputLag Patch 2 guide (steps) + DoW4Builds (alternative openers).

## Files

- `build.py` — regeneration script (edit `FACTIONS`, `STATS`, `PATCH_BY_FACTION`, then run it); also injects JSON-LD and writes `llms.txt`
- `robots.txt`, `sitemap.xml` — 11 URLs

## Updating

1. Edit data/copy in `build.py`
2. `python build.py`
3. Push changed files with `_research_tmp/push_multi.py dow4-units <dir> ...`
4. Run `python indexnow.py dow4-units` (or `--url`)

If a patch changes balance, update the dates in `.fresh` banners, the footer source line and `sitemap.xml` lastmod.
