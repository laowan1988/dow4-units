# dow4-units

Dawn of War 4 unit database — a static site targeting `dawn of war 4 units` (home) and `dawn of war 4 build order` (subpage), plus four faction pages.

Live: https://dow4-units.395632882.workers.dev/

## Pages

| Path | Target keyword | Notes |
|---|---|---|
| `/` | dawn of war 4 units | 70-unit roster, filterable by faction + search (JS only hides/shows; all 70 rows are static HTML) |
| `/space-marines/` | dawn of war 4 space marine units | 19 units, chapter differences, faction mechanics |
| `/orks/` | dawn of war 4 ork units | 22 units, Waaagh! mechanics |
| `/necrons/` | dawn of war 4 necron units | 15 units with published Dominion costs |
| `/adeptus-mechanicus/` | dawn of war 4 admech units | 14 units, Noosphere network |
| `/build-order/` | dawn of war 4 build order | 9 common openers by faction, summarised from DoW4Builds |

## Data

Compiled 16 Dec 2026 from:
- KING Art faction deep dives and Steam announcements
- Wargamer's unit roster (Apr 21, 2026)
- GameWatcher unit pages (stats, Dominion costs)
- MGN's units list
- DoW4Builds (build order shapes)

No official master stat sheet was published before launch. Only Necron Dominion costs and a few stats have been confirmed numerically; everything else is type/role only. Do not add invented numbers.

## Files

- `build.py` — regeneration script (all pages come from here; edit `FACTIONS` then run it)
- `index.html`, four faction folders and `build-order/` — generated pages
- `robots.txt`, `sitemap.xml` — 6 URLs

## Updating

1. Edit data/copy in `build.py`
2. `python build.py`
3. Push the regenerated files

If a patch changes unit balance, update the date in the `.fresh` banners (`Data checked …`) and the footer source line.
