# -*- coding: utf-8 -*-
"""Build the dow4-units static site (Dawn of War 4 unit database).

Writes:
  index.html                         (targets: dawn of war 4 units)
  space-marines/index.html           (targets: dawn of war 4 space marine units)
  orks/index.html                    (targets: dawn of war 4 ork units)
  necrons/index.html                 (targets: dawn of war 4 necron units)
  adeptus-mechanicus/index.html      (targets: dawn of war 4 admech units)
  build-order/index.html             (targets: dawn of war 4 build order)
  robots.txt, sitemap.xml, README.md
"""
import os
import html

ROOT = os.path.dirname(os.path.abspath(__file__))
BASE = "https://dow4-units.395632882.workers.dev"

CSS = """
:root{--ink:#1a1a1a;--muted:#5f5e5a;--line:#e2e2dc;--bg:#faf9f6;--card:#fff;--accent:#185fa5;--ok:#3b6d11;--okbg:#eaf3de;--warn:#854f0b;--warnbg:#faeeda;--chip:#efece4}
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:-apple-system,BlinkMacSystemFont,"Segoe UI","Helvetica Neue",Arial,sans-serif;color:var(--ink);background:var(--bg);line-height:1.65;font-size:16px}
.wrap{max-width:980px;margin:0 auto;padding:0 20px}
header{border-bottom:1px solid var(--line);background:var(--card)}
header .wrap{display:flex;align-items:center;justify-content:space-between;padding:15px 20px}
.brand{font-weight:600;font-size:16px;letter-spacing:-.2px}
.brand a{color:inherit;text-decoration:none}
nav a{color:var(--muted);text-decoration:none;font-size:14px;margin-left:18px}
nav a:hover{color:var(--accent)}
h1{font-size:31px;line-height:1.25;letter-spacing:-.6px;margin:34px 0 10px;font-weight:600}
.lede{color:var(--muted);font-size:17px;margin-bottom:22px;max-width:720px}
.fresh{background:var(--warnbg);border:1px solid #efd9a8;border-radius:10px;padding:12px 14px;font-size:13.5px;color:var(--warn);margin-bottom:22px}
.crumbs{font-size:13px;color:var(--muted);margin:22px 0 0}
.crumbs a{color:var(--accent);text-decoration:none}
section{margin:40px 0}
h2{font-size:22px;font-weight:600;letter-spacing:-.3px;margin-bottom:12px}
h3{font-size:16.5px;font-weight:600;margin:20px 0 6px}
p{color:var(--muted);margin-bottom:12px}
ul,ol{color:var(--muted);padding-left:22px;margin-bottom:12px}
li{margin-bottom:6px}
a{color:var(--accent)}
.stats{display:flex;flex-wrap:wrap;gap:12px;margin:18px 0 6px}
.stat{flex:1 1 150px;background:var(--card);border:1px solid var(--line);border-radius:10px;padding:14px 16px}
.stat b{display:block;font-size:24px;letter-spacing:-.4px;color:var(--ink)}
.stat span{font-size:13px;color:var(--muted)}
.tool{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:18px 20px;margin:14px 0 10px}
.chips{display:flex;flex-wrap:wrap;gap:8px;margin-bottom:12px}
.chips button{font:inherit;font-size:13.5px;padding:6px 12px;border-radius:999px;border:1px solid var(--line);background:var(--chip);color:var(--ink);cursor:pointer}
.chips button.on{background:var(--accent);border-color:var(--accent);color:#fff}
#q{width:100%;padding:11px 13px;font-size:15px;font-family:inherit;border:1px solid var(--line);border-radius:9px}
.count{font-size:13px;color:var(--muted);margin-top:8px}
table{width:100%;border-collapse:collapse;font-size:14px;margin:14px 0 18px;background:var(--card)}
.tw{overflow-x:auto;-webkit-overflow-scrolling:touch;margin:14px 0 18px}
.tw table{margin:0;min-width:560px}
.steps td:first-child{white-space:nowrap;font-weight:600;color:var(--ink)}
.lead-ans{background:var(--card);border:1px solid var(--line);border-left:3px solid var(--accent);border-radius:9px;padding:12px 14px;margin:0 0 10px;font-size:14.5px;color:var(--ink)}
th,td{text-align:left;padding:9px 10px;border-bottom:1px solid var(--line);vertical-align:top}
th{background:#f5f4ef;font-size:12px;text-transform:uppercase;letter-spacing:.4px;color:var(--muted);font-weight:600;white-space:nowrap}
td.ctr{white-space:nowrap;color:var(--muted);font-size:13px}
td.u{font-weight:600}
.hide{display:none}
.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:12px;margin-top:14px}
.card{display:block;background:var(--card);border:1px solid var(--line);border-radius:10px;padding:14px 16px;text-decoration:none;color:inherit}
.card b{display:block;font-size:15.5px}
.card span{font-size:13px;color:var(--muted)}
.card:hover{border-color:var(--accent)}
.faq{border-top:1px solid var(--line);padding:16px 0 0;margin-top:16px}
.faq h3{margin:0 0 5px;color:var(--ink);font-size:16px}
.faq p{margin:0;font-size:14.5px}
footer{border-top:1px solid var(--line);margin-top:56px;padding:26px 0 42px;font-size:13px;color:var(--muted)}
footer p{margin-bottom:8px;font-size:13px}
.disclaimer{background:var(--card);border:1px solid var(--line);border-radius:9px;padding:14px 16px;font-size:13px;color:var(--muted);margin-top:16px}
@media(max-width:700px){h1{font-size:24px}nav a{margin-left:10px;font-size:13px}.wrap{padding:0 14px}table{font-size:12.5px}}
"""

NAV = """<header>
  <div class="wrap">
    <div class="brand"><a href="/">DoW4 Units</a></div>
    <nav>
      <a href="/">All units</a>
      <a href="/space-marines/">Space Marines</a>
      <a href="/orks/">Orks</a>
      <a href="/necrons/">Necrons</a>
      <a href="/adeptus-mechanicus/">AdMech</a>
      <a href="/build-order/">Build order</a>
    </nav>
  </div>
</header>"""

FOOTER = """<footer>
  <div class="wrap">
    <p><b>Sources:</b> KING Art official announcements and Steam patch notes (Patch 1, 10 Dec; Patch 2, 17 Dec; 18 Dec development update; 22 Dec message), <a href="https://www.wargamer.com/warhammer-40k-dawn-of-war-4/units" rel="nofollow noopener" target="_blank">Wargamer unit roster</a>, <a href="https://gamewatcher.com/warhammer-40k-dawn-of-war-4/units/canoptek-scarabs" rel="nofollow noopener" target="_blank">GameWatcher unit pages</a>, <a href="https://dawnofwar4.mgn.gg/units-list" rel="nofollow noopener" target="_blank">MGN unit list</a>, the <a href="https://dawnofwar4.wikitactics.com/units" rel="nofollow noopener" target="_blank">Wikitactics community stat database</a> (costs, HP and build requirements, updated 21 December 2026) and <a href="https://outputlag.com/guides/dawn-of-war-4-build-orders/" rel="nofollow noopener" target="_blank">OutputLag</a> plus <a href="https://dow4builds.win/" rel="nofollow noopener" target="_blank">DoW4Builds</a> (build orders). Data checked 27 December 2026.</p>
    <p class="legal-links"><a href="/about/">About</a> · <a href="/contact/">Contact</a> · <a href="/privacy-policy/">Privacy Policy</a> · <a href="/terms/">Terms</a></p>
    <p class="disclaimer">Unofficial fan resource. Warhammer 40,000 and Dawn of War are trademarks of their respective owners; this site is not affiliated with KING Art, Deep Silver, Games Workshop or Sega. Facts and figures come from public announcements and community sources, and may change with patches. No liability is accepted for decisions made based on this page.</p>
  </div>
</footer>"""

# ---------------------------------------------------------------------------
# UNIT DATA
# name, type, role note, dominion cost (Necrons only)
# ---------------------------------------------------------------------------
FACTIONS = {
    "space-marines": {
        "name": "Space Marines",
        "plural": "Space Marine units",
        "adj": "Space Marine",
        "count_word": "19",
        "title": "Dawn of War 4 Space Marine Units — Full List & Roles (2026)",
        "desc": "All 19 Space Marine units in Dawn of War 4: Intercessors, Terminators, Dreadnoughts, Gladiator tanks, chapters and roles. Full list with types and notes.",
        "h1": "Dawn of War 4 Space Marine Units",
        "lede": "All 19 Space Marine squads, walkers, tanks and commanders in Dawn of War 4 — including the Deathwing and Ravenwing units exclusive to the Dark Angels.",
        "units": [
            ("Intercessors", "Infantry", "Bolt Rifle, Auto Bolt Rifle or Stalker Bolt Rifle; optional grenade launcher; Sergeant weapon options", ""),
            ("Assault Intercessors", "Melee infantry", "Also deployable with jump packs", ""),
            ("Infiltrators", "Infantry", "Invisible at a distance; capture points; marksman carbines; omni-scrambler", ""),
            ("Eliminators", "Sniper infantry", "Invisible at a distance; anti-infantry bolt rifles or anti-tank laser rifles", ""),
            ("Eradicators", "Infantry", "Heavy anti-tank weapons for vehicles and fortifications", ""),
            ("Outriders", "Bike", "Fast attack bikes", ""),
            ("Bladeguard Veterans", "Elite infantry", "", ""),
            ("Terminators", "Elite infantry", "Can teleport", ""),
            ("Deathwing", "Elite infantry", "Dark Angels only; slow; power fists", ""),
            ("Ravenwing", "Bike", "Dark Angels only; hit-and-run bikers", ""),
            ("Invictor Warsuit", "Walker", "", ""),
            ("Redemptor Dreadnought", "Walker", "Anti-horde or anti-elite main gun options", ""),
            ("Gladiator Reaper", "Vehicle", "Anti-infantry variant", ""),
            ("Gladiator Lancer", "Vehicle", "Long-range anti-tank variant", ""),
            ("Gladiator Valiant", "Vehicle", "Short-range anti-tank variant", ""),
            ("Repulsor Executioner", "Vehicle", "Limited transport capacity", ""),
            ("Drop Pod", "Reserves entry", "Brings reserves down from orbit", ""),
            ("Phobos Captain", "Commander", "Leader unit", ""),
            ("Lion El'Jonson", "Commander", "Dark Angels Primarch; small role", ""),
        ],
        "mech_title": "How Space Marines play",
        "mech": """<p>Space Marines are an elite army built around quality over quantity: fewer units than any other faction, but each squad is tough and upgradeable. Every unit carries an energy shield that absorbs damage before health; shields regenerate out of combat.</p>
<ul>
<li><b>Orbital reserves and drop pods:</b> units can be held in orbit and dropped by pod into any area you have vision on. A Drop Pod is listed as a roster entry that brings reserves down.</li>
<li><b>Thunderhawk relay:</b> a late-game structure lets you redeploy squads to another part of the map — useful for switching flanks on big maps.</li>
<li><b>Structure tiers:</b> in the pre-release build, squads came out of three structures — Chapel Barracks (Infiltrators, Intercessors, Assault Squads, Eliminators, Invictor Warsuit), Sanctum (Bladeguard Veterans, Eradicators, Terminators, Redemptor Dreadnought) and Armory (Outriders, Gladiator Reaper, Repulsor Executioner).</li>
</ul>
<p>The downside: high cost. Losing a squad costs more than it does for Orks, so spare units and drop pods are better than walking across the map.</p>""",
        "extra_title": "Blood Ravens vs Dark Angels",
        "extra": """<p>Both chapters share most of the roster, but their commanders and exclusive units differ. The Blood Ravens lean on stealth and psychic support (Captain Silas, Chief Librarian Jonah Orion); the Dark Angels bring heavier firepower and defence — Deathwing (slow, power fists), Ravenwing (hit-and-run bikes), Chaplain Ezrael and Captain Astoran in Terminator armour, plus Lion El'Jonson in a small role.</p>""",
        "faqs": [
            ("How many Space Marine units are in Dawn of War 4?", "19 Space Marine units and commanders are confirmed by name: 13 core units plus Drop Pod, the Dark Angels exclusives Deathwing and Ravenwing, and two commanders (Phobos Captain, Lion El'Jonson)."),
            ("Which Space Marine units are Dark Angels only?", "Deathwing, Ravenwing and Lion El'Jonson. Everything else is shared with the Blood Ravens."),
            ("What is the best Space Marine unit?", "There is no single ranking. Intercessors and Assault Intercessors are the backbone; Terminators and the Redemptor Dreadnought are the heavy hitters; Eliminators are the sniper option. Check the role notes above."),
            ("How much do Space Marine units cost in Dawn of War 4?", "Intercessor Squads cost 400 Requisition with no Power, Infiltrator Squads 350. Heavy options need Power: Terminators 550 Req + 40 Power, Redemptor Dreadnought 550 Req + 65 Power, Repulsor Executioner 700 Req + 85 Power. Commanders come from the Chapter Keep: Captain (Cyrus) 350 + 30, Chaplain 550 + 40, Chief Librarian 350 + 50, Company Master 450 + 50."),
            ("What changed for Space Marines in Patch 2?", "The Redemptor Dreadnought and Invictor Warsuit were buffed: more HP and damage, both gain Armour of Contempt on a kill or new veterancy level, and the Redemptor also gained an invulnerable save (datamine: 10%) at a higher Power cost (65). Captain (Cyrus) lost Instigator Bolt Rifle range (datamine: 90 to 60) and has a longer Combi-Plasma cooldown."),
            ("Which Space Marine commander should I build first?", "Captain (Cyrus) is the cheapest at 350 Requisition + 30 Power and builds from the Chapter Keep. Chaplain (550 + 40) suits melee and Outrider builds; Chief Librarian (350 + 50) and Company Master (450 + 50) cost more Power."),
        ],
    },
    "orks": {
        "name": "Orks",
        "plural": "Ork units",
        "adj": "Ork",
        "count_word": "22",
        "title": "Dawn of War 4 Ork Units — Full List & Roles (2026)",
        "desc": "All 22 Ork units in Dawn of War 4: Boyz, Gretchin, Squighog Riders, Meganobz, Gorkanaut, Warbosses and more. Full list with types and roles.",
        "h1": "Dawn of War 4 Ork Units",
        "lede": "All 22 Ork squads, vehicles, psykers and bosses in Dawn of War 4 — the cheapest, fastest-expanding army in the game.",
        "units": [
            ("Gretchin", "Utility infantry", "Builds structures with a nearby Ork; mans structure weapons", ""),
            ("Slugga Boyz", "Melee infantry", "Burna wargear option against massed units", ""),
            ("Boyz with Choppas", "Melee infantry", "", ""),
            ("Boyz with Shootas", "Ranged infantry", "", ""),
            ("Beast Snagga Boyz", "Heavy infantry", "Tougher than standard infantry", ""),
            ("Squighog Riders", "Cavalry", "Stikka spears; fast", ""),
            ("Stormboyz", "Jump infantry", "Jetpacks", ""),
            ("Flash Gitz", "Ranged infantry", "Snazzguns", ""),
            ("Meganobz", "Elite infantry", "Kombi-Rokkits or Kombi-Skorchas", ""),
            ("Bomb Squigs", "Explosive beasts", "", ""),
            ("Mek", "Utility infantry", "Repairs vehicles and structures", ""),
            ("Mek Guns", "Artillery", "", ""),
            ("Deffkopta", "Flying vehicle", "", ""),
            ("Deff Dread", "Walker", "", ""),
            ("Gorkanaut", "Super-heavy walker", "Rokkit barrages", ""),
            ("Battlewagon", "Heavy vehicle", "", ""),
            ("Gun Wagons", "Vehicle", "", ""),
            ("Beastboss Guzcutta", "Commander", "On foot", ""),
            ("Beastboss on Squigosaur", "Commander", "Mounted; later mount for Guzcutta in the campaign", ""),
            ("Warboss", "Commander", "", ""),
            ("Wurrboy", "Psyker", "", ""),
            ("Buzzsnap", "Psyker", "", ""),
        ],
        "mech_title": "How Orks play",
        "mech": """<p>Orks are the mirror image of the Space Marines: the cheapest units and buildings in the game, and a win condition built on flooding the map. Their strength is board control; their weakness is per-unit quality.</p>
<ul>
<li><b>Waaagh! meter:</b> builds from killing enemies, capturing points and fighting. When filled it can be triggered for a global buff (attack speed, movement and damage) — the classic Ork all-in moment.</li>
<li><b>Build anywhere:</b> Orks can throw up light structures and defences forward, without waiting for a base push.</li>
<li><b>Gretchin:</b> the builders. A Gretchin needs a nearby Ork to keep working; Ork structures come with their own weapons.</li>
<li><b>Random battlefield events:</b> drops, weapon spawns and temporary boss buffs add swing to Ork games.</li>
</ul>""",
        "extra_title": "Ork unit groups",
        "extra": """<p>At the cheap end: Gretchin and the Boyz variants (Slugga, Choppa, Shoota) fill the field. Fast attack: Squighog Riders, Stormboyz and Deffkoptas. Heavy hitters: Meganobz, Flash Gitz, Deff Dread, Battlewagon and the super-heavy Gorkanaut. Commanders: Beastboss Guzcutta (on foot), Beastboss on Squigosaur, Warboss — plus the psykers Wurrboy and Buzzsnap.</p>""",
        "faqs": [
            ("How many Ork units are in Dawn of War 4?", "22 Ork units and commanders are confirmed by name, including the psykers Wurrboy and Buzzsnap. That makes the Orks the largest roster among the four launch armies."),
            ("What is the Waaagh! mechanic?", "A meter that fills from combat, kills and captures. When full it can be triggered for a temporary global buff to Ork attack speed, movement speed and damage."),
            ("Which Ork unit is best for beginners?", "Boyz with Choppas and Slugga Boyz are cheap and easy to replace. The Beastboss is the commander most openers build towards."),
            ("How much do Ork units cost in Dawn of War 4?", "Gretchin 50 Requisition; Slugga Boyz and Shoota Boyz 160; Stormboyz 180 + 5 Power; Beast Snagga Boyz 150 + 15 Power. Many units are also gated behind Waaagh!: Flash Gitz 10, Meganobz 18, Warboss 18, Wurrboy 18, Deff Dread 28, Gunwagon 40, Gorkanaut 70."),
            ("What changed for Orks in Patch 2?", "Beast Snagga Boyz were nerfed (lower HP and armour, higher veterancy requirements, Thump Guns fixed against vehicles and structures) and the Beast Snagga Hut now costs 130 Requisition + 15 Power (was 100 + 5). Squighog Boyz, Stormboyz, Meganobz, Deff Dread and Gorkanaut were buffed; Stormboyz cost 180 Requisition and Meganobz gained an invulnerable save. Wurrboy went up to 350 Requisition + 55 Power."),
            ("What is the best Ork build order after Patch 2?", "Open Boyz Fort (150 Requisition, no Power) into Stormboyz (180 Requisition), then Meganobz once you reach 18 Waaagh!, and add a Beast Snagga Hut or a Deff Dread depending on what the enemy builds. Hut-first Beast Snagga openings still work but cost more Power than before."),
        ],
    },
    "necrons": {
        "name": "Necrons",
        "plural": "Necron units",
        "adj": "Necron",
        "count_word": "15",
        "title": "Dawn of War 4 Necron Units — Full List & Costs (2026)",
        "desc": "All 15 Necron units in Dawn of War 4 with Dominion costs: Warriors, Immortals, Scarabs, Deathmarks, Monolith, Void Dragon and more.",
        "h1": "Dawn of War 4 Necron Units",
        "lede": "All 15 Necron units and commanders in Dawn of War 4 — with the Dominion costs that have been published so far.",
        "units": [
            ("Canoptek Scarabs", "Light construct", "Effective in melee; very high mobility; low durability", "6"),
            ("Necron Warriors", "All-purpose infantry", "Hard to remove once several squads are up", "12"),
            ("Immortals", "All-purpose infantry", "", "20"),
            ("Canoptek Spyder", "Utility construct", "Builds Tomb Pylons; repairs; spawns Scarabs", "25"),
            ("Deathmarks", "Sniper infantry", "Snipers against commanders and elite infantry; can teleport", "30"),
            ("Skorpekh Destroyers", "Melee infantry", "", "40"),
            ("Triarch Stalker", "Walker", "", "45"),
            ("Lychguards", "Elite infantry", "", "50"),
            ("Canoptek Wraiths", "Melee construct", "Arrive later in a match", "55"),
            ("Lokhust Heavy Destroyer", "Elite infantry", "Anti-tank variant", "60"),
            ("Canoptek Doomstalker", "Anti-armour construct", "Doomsday Blasters", "110"),
            ("Monolith", "Super-heavy construct", "Eternity Gate; Particle Whip", "120"),
            ("C'tan Shard of the Void Dragon", "Flying monster", "", "150"),
            ("Chronomancer", "Commander", "", "45"),
            ("Skorpekh Lord", "Commander", "Leader unit", "60"),
        ],
        "mech_title": "How Necrons play",
        "mech": """<p>Necrons are a slow, durable faction: their units are hard to shift once a position is set up, and they come back rather than staying dead.</p>
<ul>
<li><b>Energy matrix:</b> Necron structures must be built inside the energy matrix; it provides regeneration to nearby units and lets fallen units revive inside it.</li>
<li><b>Dominion:</b> Necrons do not rely on standard supply points the way other factions do — their structures generate Dominion, the resource that pays for their units (see the cost column above).</li>
<li><b>Tomb Pylons and repair loops:</b> Canoptek Spyders build Tomb Pylons, repair and spawn Scarabs, keeping the front alive.</li>
<li><b>Teleportation:</b> Deathmarks can teleport, and the Monolith's Eternity Gate lets the slow army relocate.</li>
</ul>""",
        "extra_title": "Necron unit groups",
        "extra": """<p>Core line: Necron Warriors and Immortals. Elite: Lychguards, Deathmarks, Skorpekh Destroyers. Heavy: Triarch Stalker, Lokhust Heavy Destroyer, Canoptek Doomstalker, Monolith. Constructs: Scarabs, Spyder, Wraiths. Monsters: C'tan Shard of the Void Dragon. Commanders: Chronomancer and Skorpekh Lord.</p>""",
        "faqs": [
            ("How many Necron units are in Dawn of War 4?", "15 Necron units and commanders are confirmed by name, each with a published Dominion cost."),
            ("How much do Necrons cost?", "Published Dominion costs run from 6 (Canoptek Scarabs) up to 150 (C'tan Shard of the Void Dragon). The full table is above."),
            ("What does the Monolith do?", "It is the Necrons' 120 Dominion super-heavy construct, carrying an Eternity Gate and the Particle Whip."),
            ("What is the cheapest Necron unit in Dawn of War 4?", "Canoptek Scarabs at 6 Dominion. Necron Warriors cost 12, Immortals 20, Deathmarks 30, Skorpekh Destroyers 40, Triarch Stalker and Chronomancer 45, Lychguards 50, Canoptek Wraiths 55, Lokhust Heavy Destroyer and Skorpekh Lord 60, Canoptek Doomstalker 110, Monolith 120 and the C'tan Shard 150."),
            ("What changed for Necrons in Patch 2?", "Canoptek Wraiths lost some invulnerable save, Deathmarks deal less ranged damage but are more accurate, and Necron Dominion income was fixed upward on ten 4- and 6-player maps where it was lower than intended (and reduced slightly on Shattered Edifice, 4 players)."),
            ("How do Necrons make Dominion in Dawn of War 4?", "Dominion comes mainly from how much of the map your Power Matrix covers, and every Necron structure must be placed inside the Matrix. Community testing puts the income cap at roughly 100 Dominion, with returns dropping once the Matrix covers about half the map."),
        ],
    },
    "adeptus-mechanicus": {
        "name": "Adeptus Mechanicus",
        "plural": "Adeptus Mechanicus units",
        "adj": "Adeptus Mechanicus",
        "count_word": "14",
        "title": "Dawn of War 4 Adeptus Mechanicus Units — Full List (2026)",
        "desc": "All 14 Adeptus Mechanicus units in Dawn of War 4: Skitarii, Kataphrons, Kastelan Robots, Onager Dunecrawler, Knight Castellan and more.",
        "h1": "Dawn of War 4 Adeptus Mechanicus Units",
        "lede": "All 14 Adeptus Mechanicus units and commanders in Dawn of War 4 — the node-network army that fights with long-range firepower and big walkers.",
        "units": [
            ("Skitarii Rangers", "Infantry", "Ranged firepower", ""),
            ("Skitarii Vanguard", "Infantry", "", ""),
            ("Ruststalkers", "Melee infantry", "Sicarian Ruststalkers; melee unit that lures enemies in", ""),
            ("Corpuscarii Electro-Priests", "Infantry", "", ""),
            ("Tech-Priest", "Commander", "", ""),
            ("Datasmith", "Utility", "Changes Kastelan programming mid-battle", ""),
            ("Kastelan Robots", "Walker", "", ""),
            ("Kataphron Breacher", "Heavy infantry", "", ""),
            ("Kataphron Destroyer", "Heavy infantry", "Plasma or grav-cannons", ""),
            ("Ironstrider Ballistarius", "Walker", "Quick, nimble", ""),
            ("Onager Dunecrawler", "Walker", "Heavy", ""),
            ("Skorpius Disintegrator", "Vehicle", "Long range", ""),
            ("Knight Castellan", "Knight", "House Raven; arrives by Drop Keep", ""),
            ("Skitarii Marshal", "Commander", "", ""),
        ],
        "mech_title": "How Adeptus Mechanicus play",
        "mech": """<p>The Adeptus Mechanicus fight through a web of connected nodes: buildings and units benefit from Noospheric buffs when they are linked, and its firepower is long range.</p>
<ul>
<li><b>Noosphere network:</b> a linked network of nodes buffs your army — build the network early and keep it connected.</li>
<li><b>Doctrine and robots:</b> Tech-Priests and Datasmiths manage the machines; the Datasmith changes Kastelan programming mid-battle.</li>
<li><b>House Raven:</b> the Knight Castellan arrives by Drop Keep, giving the faction a titan-scale finisher.</li>
<li><b>Long-range fire:</b> Skorpius Disintegrator and Onager Dunecrawler are the heavy shooters backing the Skitarii screen.</li>
</ul>""",
        "extra_title": "AdMech unit groups",
        "extra": """<p>Line infantry: Skitarii Rangers, Skitarii Vanguard, Corpuscarii Electro-Priests and Kataphrons. Melee: Ruststalkers and the Knight Castellan's support crews. Walkers: Ironstrider Ballistarius, Onager Dunecrawler, Kastelan Robots. Commanders: Tech-Priest and Skitarii Marshal.</p>""",
        "faqs": [
            ("How many Adeptus Mechanicus units are in Dawn of War 4?", "14 Adeptus Mechanicus units and commanders are confirmed by name."),
            ("What is the Noosphere network?", "A system of linked nodes that grants buffs to the faction's units and structures. Building it early is the core of most AdMech openers."),
            ("Who is the Knight Castellan?", "A House Raven knight that arrives by Drop Keep — the largest single unit available to the faction."),
            ("How much do Adeptus Mechanicus units cost?", "Skitarii Rangers and Vanguards 100 Requisition; Cybernetica Datasmith 90; Kataphron Breachers and Destroyers 190 + 15 Power; Corpuscarii Electro-priests 250 + 20; Sicarian Ruststalkers 300 + 35; Ironstrider Ballistarius 370 + 30; Kastelan Robot Maniple 400 + 50; Onager Dunecrawler 550 + 60; Skorpius Disintegrator 620 + 110; Knight Castellan 1,000 + 380. Several units also need a Noosphere network level: Corpuscarii 4, Ironstrider and Kastelan 5, Skorpius 7."),
            ("What changed for Adeptus Mechanicus in Patch 1 and Patch 2?", "Patch 1 nerfed Sicarian Ruststalkers: lower overall damage, lower armour penetration, far less damage against vehicles and structures, and higher Requisition and Power cost (datamine: 300 Req + 35 Power). Patch 2 increased Kataphron Destroyer Flamer range."),
        ],
    },
}

# ---------------------------------------------------------------------------
# COMMUNITY STAT DATABASE (added 27 Dec 2026)
# Costs, build requirements, squad size and HP per unit.
# Source: dawnofwar4.wikitactics.com/units (community database, updated 21 Dec 2026).
# Numbers are a player-compiled read of the in-game data, not an official KING Art sheet.
# Tuple: (unit, role, primary weapon, cost, requires, squad size, HP)
# ---------------------------------------------------------------------------
STATS = {
    "space-marines": [
        ("Assault Intercessor Squad", "Melee infantry", "Heavy Bolt Pistol", "400 Req", "Chapel Barracks", "5", "1,700"),
        ("Bladeguard Veteran Squad", "Melee infantry", "Power sword", "500 Req + 20 Power", "Sanctum", "3", "2,400"),
        ("Captain (Cyrus)", "Commander", "Instigator Bolt Rifle", "350 Req + 30 Power", "Chapter Keep", "1", "800"),
        ("Chaplain", "Commander", "Twin Bolt-rifle", "550 Req + 40 Power", "Chapter Keep", "1", "1,600"),
        ("Chief Librarian", "Commander", "Heavy Bolt Pistol", "350 Req + 50 Power", "Chapter Keep", "1", "2,000"),
        ("Company Master", "Commander", "Storm Bolter", "450 Req + 50 Power", "Chapter Keep", "1", "3,000"),
        ("Eliminator Squad", "Sniper infantry", "Bolt Sniper", "450 Req", "Chapel Barracks", "3", "900"),
        ("Eradicator Squad", "Anti-armour infantry", "Melta Rifle", "450 Req + 20 Power", "Sanctum", "3", "1,800"),
        ("Gladiator Reaper", "Anti-infantry vehicle", "Twin Heavy Onslaught Gatling Cannon", "600 Req + 65 Power", "Armoury", "1", "6,800"),
        ("Gladiator Valiant", "Anti-armour vehicle", "Twin Las Talon", "Reaper conversion", "Gladiator Reaper (Valiant Pattern)", "1", "6,800"),
        ("Infiltrator Squad", "Light infantry", "Bolt Carbine", "350 Req", "Chapter Keep / Chapel Barracks", "5", "1,100"),
        ("Intercessor Squad", "All-purpose infantry", "Bolt Rifle", "400 Req", "Chapel Barracks", "5", "1,400"),
        ("Invictor Tactical Warsuit", "Anti-infantry walker", "Incendium Cannon", "470 Req + 40 Power", "Chapel Barracks", "1", "4,300"),
        ("Lion El'Jonson", "Primarch", "Melee attack", "Campaign only", "Not fieldable in skirmish", "1", "17,500"),
        ("Outrider Squad", "Melee infantry (bikes)", "Twin Bolt-rifle", "450 Req + 15 Power", "Armoury", "3", "1,950"),
        ("Redemptor Dreadnought", "All-purpose walker", "Heavy Onslaught Gatling Cannon", "550 Req + 65 Power", "Armoury / Sanctum", "1", "6,500"),
        ("Repulsor Executioner", "Super-heavy vehicle", "Macro Plasma Incinerator", "700 Req + 85 Power", "Armoury", "1", "9,500"),
        ("Terminator Squad", "Elite infantry", "Storm Bolter", "550 Req + 40 Power", "Sanctum", "5", "3,100"),
    ],
    "orks": [
        ("Beast Snagga Boyz", "All-purpose infantry", "Slugga", "150 Req + 15 Power", "Beast Snagga Hut", "10", "2,300"),
        ("Beastboss", "Commander", "Kustom Shoota", "375 Req + 20 Power", "Mega Bossbunka, 10 Waaagh!", "1", "2,800"),
        ("Beastboss on Squigosaur", "Commander", "Big Slugga", "550 Req + 40 Power", "Mega Bossbunka, 18 Waaagh!", "1", "2,800"),
        ("Bomb Squig Horde", "Explosive beasts", "Detonates", "50 Req + 25 Power", "Beast Snagga Hut", "5", "600"),
        ("Buzzsnap", "Psyker infantry", "Eyez of Mork", "Campaign only", "Mega Bossbunka, 18 Waaagh! (not in skirmish)", "1", "1,700"),
        ("Deff Dread", "All-purpose walker", "Big Shoota", "380 Req + 40 Power", "Scrap 'Eap, 28 Waaagh!", "1", "5,000"),
        ("Deffkoptas", "Flying infantry", "Rokkit", "280 Req + 20 Power", "Scrap 'Eap", "3", "2,100"),
        ("Flash Gitz", "Anti-armour infantry", "Snazzgun", "250 Req + 25 Power", "Boyz Fort, 10 Waaagh!", "5", "2,500"),
        ("Gorkanaut", "Super-heavy walker", "Mega Shoota", "1,000 Req + 120 Power", "70 Waaagh!", "1", "15,000"),
        ("Gretchin", "Utility infantry", "Grotblasta", "50 Req", "Mega Bossbunka", "10", "600"),
        ("Gunwagon", "All-purpose vehicle", "Kannon", "450 Req + 50 Power", "Scrap 'Eap, 40 Waaagh!", "1", "6,500"),
        ("Meganobz", "Elite infantry", "Kustom Shoota", "320 Req + 40 Power", "Boyz Fort, 18 Waaagh!", "3", "5,400"),
        ("Mekboy", "Utility infantry", "Kustom Mega Slugga", "100 Req + 10 Power", "Scrap 'Eap", "1", "1,000"),
        ("Shoota Boyz", "Light infantry", "Shoota", "160 Req", "Mega Bossbunka / Boyz Fort", "10", "1,200"),
        ("Slugga Boyz", "Melee infantry", "Slugga", "160 Req", "Mega Bossbunka / Boyz Fort", "10", "1,400"),
        ("Squighog Boyz", "Melee infantry", "Stikka", "250 Req + 20 Power", "Beast Snagga Hut", "3", "2,100"),
        ("Squigosaur", "Apex beast", "Melee attack", "Campaign only", "Not fieldable in skirmish", "1", "4,100"),
        ("Stormboyz", "Jump infantry", "Slugga", "180 Req + 5 Power", "Boyz Fort", "10", "2,600"),
        ("Warboss", "Commander", "Kustom Shoota", "400 Req + 30 Power", "Mega Bossbunka, 18 Waaagh!", "1", "3,500"),
        ("Wurrboy", "Psyker infantry", "Eyez of Mork", "350 Req + 55 Power", "Beast Snagga Hut, 18 Waaagh!", "1", "1,700"),
    ],
    "necrons": [
        ("C'tan Shard of the Void Dragon", "Flying monster", "Spear of the Void Dragon", "150 Dominion", "Tomb Citadel IV", "1", "10,000"),
        ("Canoptek Doomstalker", "Anti-armour construct", "Doomsday Blaster", "110 Dominion", "Canoptek Foundry (Citadel IV)", "1", "4,000"),
        ("Canoptek Scarabs", "Light constructs", "Claws", "6 Dominion", "Tomb Citadel / Canoptek Foundry", "3", "1,050"),
        ("Canoptek Spyder", "Utility construct", "Claws", "25 Dominion", "Canoptek Foundry", "1", "1,500"),
        ("Canoptek Wraiths", "Melee constructs", "Claws", "55 Dominion", "Canoptek Foundry (Citadel II+)", "3", "2,400"),
        ("Chronomancer", "Commander", "Aeonstave", "45 Dominion", "Tomb Citadel I+", "1", "2,000"),
        ("Deathmarks", "Sniper infantry", "Synaptic Disintegrator", "30 Dominion", "Tomb Citadel II+", "5", "1,000"),
        ("Immortals", "All-purpose infantry", "Gauss Blaster", "20 Dominion", "Tomb Citadel II+", "5", "2,000"),
        ("Lokhust Heavy Destroyer", "Elite infantry", "Enmitic Exterminator", "60 Dominion", "Destroyer Crypt (Citadel III+)", "1", "2,000"),
        ("Lychguards", "Elite infantry", "Hyperphase Sword", "50 Dominion", "Tomb Citadel III+", "5", "2,750"),
        ("Monolith", "Super-heavy construct", "Particle Whip", "120 Dominion", "Tomb Citadel IV", "1", "7,000"),
        ("Necron Warriors", "All-purpose infantry", "Gauss Flayers", "12 Dominion", "Tomb Citadel I+", "10", "2,100"),
        ("Skorpekh Destroyers", "Melee infantry", "Hyperphase Threshers", "40 Dominion", "Destroyer Crypt", "3", "2,550"),
        ("Skorpekh Lord", "Commander", "Enmitic Annihilator", "60 Dominion", "Tomb Citadel I+", "1", "2,200"),
        ("Triarch Stalker", "All-purpose walker", "Heat Ray", "45 Dominion", "Tomb Citadel II+", "1", "3,000"),
    ],
    "adeptus-mechanicus": [
        ("Corpuscarii Electro-priests", "All-purpose infantry", "Gauntlets", "250 Req + 20 Power", "Omnissian Cult (Noosphere 4)", "5", "1,500"),
        ("Cybernetica Datasmith", "Utility infantry", "Gamma Pistol", "90 Req", "Dominus Forgeshrine / Omnissian Cult", "1", "500"),
        ("Ironstrider Ballistarius", "Anti-infantry walker", "Twin Cognis Autocannon", "370 Req + 30 Power", "War Cohort Altar (Noosphere 5)", "1", "2,000"),
        ("Kastelan Robot Maniple", "Elite constructs", "Incendine Combustor", "400 Req + 50 Power", "Omnissian Cult (Noosphere 5)", "2", "2,200"),
        ("Kataphron Breachers", "Anti-armour infantry", "Heavy Arc Rifle", "190 Req + 15 Power", "Omnissian Cult", "3", "1,800"),
        ("Kataphron Destroyers", "All-purpose infantry", "Heavy Grav-cannon", "190 Req + 15 Power", "Omnissian Cult", "3", "1,800"),
        ("Knight Castellan", "Super-heavy walker", "Plasma Decimator", "1,000 Req + 380 Power", "Drop Keep (House Raven)", "1", "7,000"),
        ("Nulpherus-1", "Hero", "Volkite Blaster", "Campaign only", "Not fieldable in skirmish", "1", "1,000"),
        ("Onager Dunecrawler", "Anti-infantry walker", "Eradication Beamer", "550 Req + 60 Power", "War Cohort Armoury", "1", "3,200"),
        ("Sicarian Ruststalkers", "Melee infantry", "Transonic blades", "300 Req + 35 Power", "War Cohort Altar", "5", "1,000"),
        ("Skitarii Marshal", "Commander", "Plasma Caliver", "370 Req + 30 Power", "Dominus Forgeshrine", "3", "1,970"),
        ("Skitarii Rangers", "All-purpose infantry", "Galvanic Rifle", "100 Req", "War Cohort Altar", "10", "1,100"),
        ("Skitarii Vanguards", "Light infantry", "Radium Carbine", "100 Req", "War Cohort Altar", "10", "1,100"),
        ("Skorpius Disintegrator", "Vehicle", "Ferrumite Cannon", "620 Req + 110 Power", "War Cohort Armoury (Noosphere 7)", "1", "4,200"),
        ("Technoarcheologist", "Commander", "Eradication Pistol", "400 Req + 35 Power", "Dominus Forgeshrine", "1", "2,200"),
    ],
}


def stats_table(key):
    rows = []
    for (name, role, weapon, cost, req, squad, hp) in STATS[key]:
        rows.append(
            '        <tr><td class="u">%s</td><td>%s</td><td>%s</td><td class="ctr">%s</td><td>%s</td><td class="ctr">%s</td><td class="ctr">%s</td></tr>'
            % (esc(name), esc(role), esc(weapon), esc(cost), esc(req), esc(squad), esc(hp))
        )
    return ('<div class="tw"><table>\n      <thead><tr><th>Unit</th><th>Role</th><th>Primary weapon</th><th>Cost</th><th>Requires</th><th>Squad</th><th>HP</th></tr></thead>\n      <tbody>\n%s\n      </tbody>\n    </table></div>' % "\n".join(rows))


# Official patch changes per faction (steam_community_announcements, app 2272360)
PATCH_BY_FACTION = {
    "orks": """<h3>Patch 2 (17 December 2026) — Orks were the focus</h3>
<ul>
<li><b>Beast Snagga Boyz</b> — fixed Thump Guns dealing more damage than intended against vehicles and structures; reduced HP and armour; higher experience required for veterancy levels. Community datamine: HP 3,000 → 2,300, armour 3 → 2.</li>
<li><b>Squighog Riders</b> — increased HP (datamine: 1,500 → 2,100) and increased melee damage against everything except structures.</li>
<li><b>Stormboyz</b> — reduced Requisition cost (210 → 180), increased HP and melee damage.</li>
<li><b>Meganobz</b> — increased HP; added an Invulnerable Save (datamine: 15%).</li>
<li><b>Deff Dread</b> — increased HP (4,000 → 5,000) and melee damage, reduced Requisition cost (430 → 380), increased Big Shoota and Kustom Mega-Blasta damage.</li>
<li><b>Gorkanaut</b> — increased HP, melee damage and Mega Shoota ranged damage.</li>
<li><b>Wurrboy</b> — increased Requisition and Power costs (datamine: 200/30 → 350/55).</li>
<li><b>Gorgutz / Warboss</b> — Shokk Rifle rebalanced to match its tooltip (much lower overall damage, more against vehicles and monsters, less against structures); Kustom Mega-Blasta damage increased, especially against vehicles and structures.</li>
<li><b>Beast Snagga Hut</b> — increased Requisition and Power cost (datamine: 100/5 → 130/15).</li>
</ul>
<p>Not itemised in the official notes but found in the patch 2 game files by community datamines: Deffkoptas 300 → 280 Requisition and Gunwagon 500 → 450 Requisition.</p>
""",
    "space-marines": """<h3>Patch 2 (17 December 2026) — Walkers buffed, Captain adjusted</h3>
<ul>
<li><b>Redemptor Dreadnought</b> — increased HP, melee damage, Macro Plasma Incinerator and Heavy Onslaught Gatling damage, and Heavy Flamer range; increased Power cost (datamine: 55 → 65); added an Invulnerable Save (datamine: 10%) and Armour of Contempt (gained when killing an enemy unit or reaching a new veterancy level); fixed the Heavy Onslaught Gatling variant moving too close to its target on an attack order.</li>
<li><b>Invictor Warsuit</b> — increased HP, melee damage and Twin Ironhail Autocannon damage; added Armour of Contempt (same trigger).</li>
<li><b>Captain (Cyrus)</b> — reduced Instigator Bolt Rifle range (datamine: 90 → 60); increased Combi-Plasma ability cooldown.</li>
</ul>
<p>Community datamine also reports Eliminator Squad range reduced from 70 to 60.</p>
""",
    "necrons": """<h3>Patch 2 (17 December 2026) — small nerfs and Dominion fixes</h3>
<ul>
<li><b>Canoptek Wraiths</b> — reduced Invulnerable Save.</li>
<li><b>Deathmarks</b> — reduced ranged damage, increased accuracy.</li>
<li><b>Necron Dominion income</b> — fixed income being lower than intended on Ruin's Promise, Silent Desolation, Factory Assault, Machine District, Hivehold, Bad Zones, Cold Haven and Shattered Edifice (4 players) and Scarred Land and Labyrinth of Steel (6 players); slightly reduced Dominion income on Shattered Edifice (4 players) to match similar maps.</li>
</ul>
""",
    "adeptus-mechanicus": """<h3>Patch 1 (10 December 2026) — Ruststalkers nerfed</h3>
<ul>
<li><b>Sicarian Ruststalkers</b> — kept their assassin role but became less effective against vehicles and structures and more expensive in numbers: reduced overall damage, reduced armour penetration, reduced damage against vehicles and structures, increased Requisition and Power costs (datamine: 240 Req + 18 Power → 300 Req + 35 Power).</li>
</ul>
<h3>Patch 2 (17 December 2026)</h3>
<ul>
<li><b>Kataphron Destroyers</b> — increased Flamer range.</li>
</ul>
""",
}

UNIT_ORDER = ["space-marines", "orks", "necrons", "adeptus-mechanicus"]

# ---------------------------------------------------------------------------
# HTML helpers
# ---------------------------------------------------------------------------

def esc(s):
    return html.escape(s, quote=True)


def table_rows(units, with_cost=True, show_faction=False, faction_name=""):
    out = []
    for (name, typ, note, cost) in units:
        fattr = ' data-f="%s"' % esc(faction_name) if show_faction else ""
        out.append(
            '        <tr%s><td class="u">%s</td>%s<td class="ctr">%s</td><td>%s</td>' % (
                fattr,
                esc(name),
                ('<td class="ctr">%s</td>' % esc(faction_name)) if show_faction else "",
                esc(typ),
                esc(note),
            )
            + ('<td class="ctr">%s</td>' % esc(cost) if with_cost else "")
            + "</tr>"
        )
    return "\n".join(out)


def page(title, desc, canonical, body, css_extra=""):
    return """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="ga4-id" content="G-EH47XBJ3GL">
<title>%s</title>
<meta name="description" content="%s">
<link rel="canonical" href="%s">
<style>
%s
%s
</style>
</head>
<body>

%s

<main class="wrap">

%s

</main>

%s

<script src="/cookie-consent.js" defer></script>
<script type='module' src='https://static.cloudflareinsights.com/beacon.min.js' data-cf-beacon='{"token": "77e2b0d5337241bfb50f466ede884472"}'></script>
</body>
</html>
""" % (esc(title), esc(desc), esc(canonical), CSS, css_extra, NAV, body, FOOTER)


# ---------------------------------------------------------------------------
# HOME
# ---------------------------------------------------------------------------
all_rows = []
for key in UNIT_ORDER:
    f = FACTIONS[key]
    for (name, typ, note, cost) in f["units"]:
        all_rows.append(
            '        <tr data-f="%s" data-k="%s"><td class="u">%s</td><td class="ctr">%s</td><td class="ctr">%s</td><td>%s</td><td class="ctr">%s</td></tr>'
            % (esc(f["name"]), esc((name + " " + typ + " " + note).lower()), esc(name), esc(f["name"]), esc(typ), esc(note), esc(cost) if cost else "—")
        )
all_rows = "\n".join(all_rows)

total_units = sum(len(FACTIONS[k]["units"]) for k in UNIT_ORDER)

home = """
  <h1>Dawn of War 4 Units</h1>
  <p class="lede">The full Dawn of War 4 unit roster: 70 squads, vehicles, walkers, constructs and commanders across the four launch armies. Filter by faction or search below.</p>

  <div class="fresh">
    <div><b>Data checked 27 December 2026.</b> Roster names from KING Art's faction deep dives and Steam announcements, Wargamer's roster, GameWatcher unit pages and MGN's unit list. Costs, HP and build requirements from the community stat database at wikitactics (updated 21 December 2026). Patch changes from KING Art's official Patch 1 and Patch 2 notes. Balances change with patches — verify before acting.</div>
  </div>
  <div style="background:#fff;border:1px solid #e2e2dc;border-left:3px solid #c8402e;border-radius:9px;padding:12px 14px;margin-top:10px;font-size:14px;color:#5f5e5a"><b style="color:#1a1a1a">Patch 2 (17 Dec 2026):</b> balance changes focused on the Orks and Walker units, plus gameplay and stability fixes, quality-of-life improvements, and 100+ new Space Marine decals in the editor. Per-unit changes are listed on each faction page.<br><b>22 Dec 2026 — KING Art end-of-year message:</b> 22M+ battles played since launch; Necrons hold the highest multiplayer win rate (55.5%); the first free content drop of 2027 is <b>Crusade Mode</b> (early 2027), with pings, spectator mode, replays and new maps before it. <a href="/patch-notes/">See the roadmap →</a></div>

  <div class="stats">
    <div class="stat"><b>4</b><span>launch armies: Space Marines, Orks, Necrons, Adeptus Mechanicus</span></div>
    <div class="stat"><b>70</b><span>combat units &amp; commanders named on this page</span></div>
    <div class="stat"><b>100+</b><span>total units and buildings (KING Art's official figure)</span></div>
    <div class="stat"><b>Dec 3, 2026</b><span>release date (PC)</span></div>
  </div>

  <section id="roster">
    <h2>How many units are in Dawn of War 4?</h2>
    <p>KING Art's official figure is <b>more than 100 distinct units and buildings</b> across the four launch armies, plus per-squad wargear loadouts. This page lists the <b>70 combat units and commanders</b> that have been confirmed by name — the rest of the 100+ are structures and unlisted defences.</p>
    <p>Browse by faction: <a href="/space-marines/">Space Marines (19)</a> · <a href="/orks/">Orks (22)</a> · <a href="/necrons/">Necrons (15)</a> · <a href="/adeptus-mechanicus/">Adeptus Mechanicus (14)</a>. For opener advice see the <a href="/build-order/">Dawn of War 4 build order</a> page, and for what changed since launch the <a href="/patch-notes/">patch notes &amp; development updates</a>.</p>

    <h2>Dawn of War 4 unit roster</h2>
    <div class="tool">
      <div class="chips" id="chips">
        <button data-f="" class="on" type="button">All factions (70)</button>
        <button data-f="Space Marines" type="button">Space Marines (19)</button>
        <button data-f="Orks" type="button">Orks (22)</button>
        <button data-f="Necrons" type="button">Necrons (15)</button>
        <button data-f="Adeptus Mechanicus" type="button">Adeptus Mechanicus (14)</button>
      </div>
      <input id="q" type="search" placeholder="Search a unit, e.g. Gorkanaut, Scarabs, Dreadnought…" aria-label="Search units">
      <div class="count" id="count">Showing 70 of 70 units</div>
    </div>
    <table>
      <thead><tr><th>Unit</th><th>Faction</th><th>Type</th><th>Role &amp; notes</th><th>Dominion (Necrons)</th></tr></thead>
      <tbody id="tb">
""" + all_rows + """
      </tbody>
    </table>
    <p>Costs are in <b>Requisition</b> and <b>Power</b> for Space Marines, Orks and Adeptus Mechanicus, and in <b>Dominion</b> for Necrons. KING Art has not published an official stat sheet — full per-unit costs, HP and build requirements for every faction are on the faction pages, taken from the community database at wikitactics (updated 21 December 2026).</p>
  </section>

  <section id="factions">
    <h2>Dawn of War 4 factions compared</h2>
    <div class="tw"><table>
      <thead><tr><th>Faction</th><th>Units in stat database</th><th>Economy</th><th>Pick rate</th><th>Win rate</th><th>Signature mechanic</th></tr></thead>
      <tbody>
        <tr><td class="u"><a href="/space-marines/">Space Marines</a></td><td class="ctr">18</td><td>Requisition + Power</td><td class="ctr">41.5%</td><td class="ctr">50.5%</td><td>Elite squads with energy shields; orbital reserves and Drop Pods; Thunderhawk relay</td></tr>
        <tr><td class="u"><a href="/orks/">Orks</a></td><td class="ctr">20</td><td>Requisition + Power + Waaagh!</td><td class="ctr">19.3%</td><td class="ctr">44.5%</td><td>Cheapest units; Waaagh! meter; build anywhere; infantry can put up buildings</td></tr>
        <tr><td class="u"><a href="/necrons/">Necrons</a></td><td class="ctr">15</td><td>Dominion</td><td class="ctr">21.9%</td><td class="ctr">55.5%</td><td>Energy matrix (Power Matrix) regeneration and revival; Dominion income scales with map coverage</td></tr>
        <tr><td class="u"><a href="/adeptus-mechanicus/">Adeptus Mechanicus</a></td><td class="ctr">15</td><td>Requisition + Power</td><td class="ctr">17.3%</td><td class="ctr">48.0%</td><td>Noosphere network of linked nodes; long-range firepower; Knight Castellan via Drop Keep</td></tr>
      </tbody>
    </table></div>
    <p>Pick and win rates are KING Art's official multiplayer figures from launch to Patch 2 (22 December 2026). KING Art notes that Necrons perform best in mid-length battles, Adeptus Mechanicus in longer ones, and that Ork win rates fall as battles go on while Space Marine win rates stay consistent.</p>

    <h3>Unit costs at a glance</h3>
    <div class="tw"><table>
      <thead><tr><th>Faction</th><th>Cheapest unit</th><th>Basic line squad</th><th>Most expensive unit</th></tr></thead>
      <tbody>
        <tr><td class="u">Space Marines</td><td>Infiltrator Squad — 350 Req</td><td>Intercessor Squad — 400 Req</td><td>Repulsor Executioner — 700 Req + 85 Power</td></tr>
        <tr><td class="u">Orks</td><td>Gretchin — 50 Req</td><td>Slugga Boyz / Shoota Boyz — 160 Req</td><td>Gorkanaut — 1,000 Req + 120 Power (70 Waaagh!)</td></tr>
        <tr><td class="u">Necrons</td><td>Canoptek Scarabs — 6 Dominion</td><td>Necron Warriors — 12 Dominion</td><td>C'tan Shard of the Void Dragon — 150 Dominion</td></tr>
        <tr><td class="u">Adeptus Mechanicus</td><td>Skitarii Rangers / Vanguards — 100 Req</td><td>Skitarii Rangers / Vanguards — 100 Req</td><td>Knight Castellan — 1,000 Req + 380 Power</td></tr>
      </tbody>
    </table></div>
  </section>

  <section>
    <h2>Unit types in Dawn of War 4</h2>
    <div class="tw"><table>
      <thead><tr><th>Type</th><th>What it covers</th><th>Examples</th></tr></thead>
      <tbody>
        <tr><td class="u">Line infantry</td><td>Cheap, upgradeable squads that capture points and form the backbone of every army</td><td>Intercessor Squad, Necron Warriors, Immortals, Skitarii Rangers, Slugga Boyz, Shoota Boyz</td></tr>
        <tr><td class="u">Melee and jump infantry</td><td>Fast or durable squads that close distance and break ranged lines</td><td>Assault Intercessor Squad, Bladeguard Veterans, Stormboyz, Squighog Boyz, Skorpekh Destroyers, Sicarian Ruststalkers</td></tr>
        <tr><td class="u">Ranged specialists</td><td>Snipers and anti-armour squads with a narrow job against one target type</td><td>Eliminator Squad, Deathmarks, Eradicator Squad, Flash Gitz, Kataphron Breachers</td></tr>
        <tr><td class="u">Walkers</td><td>Armoured single models that trade fire and soak anti-infantry damage</td><td>Redemptor Dreadnought, Invictor Warsuit, Deff Dread, Triarch Stalker, Onager Dunecrawler, Ironstrider Ballistarius, Kastelan Robots</td></tr>
        <tr><td class="u">Vehicles</td><td>Heavy armour and super-heavies that anchor a late push</td><td>Gladiator Reaper, Gladiator Valiant, Repulsor Executioner, Gunwagon, Monolith, Skorpius Disintegrator, Knight Castellan</td></tr>
        <tr><td class="u">Constructs</td><td>Necron Canoptek machines and AdMech robot maniples — cheap, expendable or support-focused</td><td>Canoptek Scarabs, Canoptek Spyder, Canoptek Wraiths, Canoptek Doomstalker, Kastelan Robots</td></tr>
        <tr><td class="u">Commanders</td><td>Leaders with abilities and buffs; most factions can field one of each type at a time</td><td>Captain (Cyrus), Chaplain, Chief Librarian, Company Master, Warboss, Beastboss, Chronomancer, Skorpekh Lord, Technoarcheologist</td></tr>
        <tr><td class="u">Explosive beasts and psyker infantry</td><td>Ork utility entries: walking bombs and Waaagh!-gated psykers</td><td>Bomb Squig Horde, Wurrboy, Buzzsnap</td></tr>
        <tr><td class="u">Monsters and super-heavies</td><td>Game-ending centerpieces</td><td>C'tan Shard of the Void Dragon, Gorkanaut, Monolith, Knight Castellan</td></tr>
      </tbody>
    </table></div>
  </section>

  <section id="stats">
    <h2>Dawn of War 4 unit stats and how units are grouped</h2>
    <p>KING Art has not released an official stat sheet. What is public falls into three buckets:</p>
    <ul>
      <li><b>Costs, HP and build requirements</b> — the community database at wikitactics (updated 21 December 2026) tracks every recruitable unit: cost in Requisition and Power (or Dominion), which building unlocks it, squad size and HP. Each faction page reproduces that table next to the roster. Treat it as a player-compiled snapshot, not a KING Art sheet.</li>
      <li><b>Roles and weapons</b> — unit type and primary weapon for every unit, from the same database and KING Art's faction deep dives.</li>
      <li><b>Patch-adjusted values</b> — where Patch 1 (10 December) or Patch 2 (17 December) changed a unit, the change is listed on the faction page and in the <a href="/patch-notes/">patch notes</a>. Some patch numbers come from community datamines because the official notes describe changes without figures.</li>
    </ul>
    <p><b>Grouping units by role:</b> the four armies share the same role skeleton — a cheap line squad for map control, dedicated melee, a sniper or anti-armour specialist, walkers and vehicles for the mid game, and a commander. Space Marines pay more per squad and get energy shields; Orks pay the least and gate their best units behind the Waaagh! meter; Necrons spend only Dominion and revive on their Power Matrix; Adeptus Mechanicus ties discounts and unlocks to Noosphere network levels.</p>
    <p><b>Grouping units in-game:</b> select several squads and assign them to a control group with Ctrl + number, then recall with the number key. Shift-queue capture orders at the start of a match and right-click a squad's reinforce button to turn on auto-reinforce. On this site, units are grouped by faction (<a href="/space-marines/">Space Marines</a>, <a href="/orks/">Orks</a>, <a href="/necrons/">Necrons</a>, <a href="/adeptus-mechanicus/">Adeptus Mechanicus</a>), by type (the table above) and by role in the roster filter.</p>
  </section>

  <section>
    <h2>Faction guides</h2>
    <div class="cards">
      <a class="card" href="/space-marines/"><b>Space Marines units</b><span>19 units · elite, shields, orbital reserves</span></a>
      <a class="card" href="/orks/"><b>Ork units</b><span>22 units · cheapest army, Waaagh! meter</span></a>
      <a class="card" href="/necrons/"><b>Necron units</b><span>15 units · Dominion costs, energy matrix</span></a>
      <a class="card" href="/adeptus-mechanicus/"><b>Adeptus Mechanicus units</b><span>14 units · Noosphere network, knights</span></a>
      <a class="card" href="/build-order/"><b>Dawn of War 4 build orders</b><span>Common openers for all four factions</span></a>
      <a class="card" href="/patch-notes/"><b>Patch notes &amp; 2027 roadmap</b><span>Patch 1, Patch 2, the 18 Dec dev update and the 22 Dec KING Art message</span></a>
    </div>
  </section>

  <section>
    <h2>Common questions</h2>
    <div class="faq">
      <h3>How many units are in Dawn of War 4?</h3>
      <p>More than 100 units and buildings in total across four armies (KING Art's official figure). 70 combat units and commanders are confirmed by name and listed above.</p>
    </div>
    <div class="faq">
      <h3>Which faction has the most units?</h3>
      <p>The Orks, with 22 confirmed units and commanders. Space Marines have 19, Necrons 15 and Adeptus Mechanicus 14.</p>
    </div>
    <div class="faq">
      <h3>What are the four launch factions?</h3>
      <p>Space Marines (Blood Ravens and Dark Angels chapters), Orks, Necrons and Adeptus Mechanicus.</p>
    </div>
    <div class="faq">
      <h3>Are the unit stats in the game final?</h3>
      <p>No. KING Art has not published an official stat sheet, and Patch 1 (10 December) and Patch 2 (17 December) both changed unit numbers. The costs and HP on this site are a community-database snapshot (wikitactics, 21 December 2026) with official patch changes noted; verify in-game before acting on a number.</p>
    </div>
    <div class="faq">
      <h3>What unit stats are published for Dawn of War 4?</h3>
      <p>Costs (Requisition + Power, or Dominion for Necrons), build requirements, squad size and HP for every recruitable unit — listed per faction on the <a href="/space-marines/">Space Marine</a>, <a href="/orks/">Ork</a>, <a href="/necrons/">Necron</a> and <a href="/adeptus-mechanicus/">Adeptus Mechanicus</a> unit pages. The community database also tracks armour, speed and damage multipliers.</p>
    </div>
    <div class="faq">
      <h3>What is the cheapest unit in Dawn of War 4?</h3>
      <p>Gretchin (Orks) at 50 Requisition and Canoptek Scarabs (Necrons) at 6 Dominion are the cheapest units in the game. Among line squads, Skitarii Rangers and Vanguards cost 100 Requisition, Ork Boyz 160, Necron Warriors 12 Dominion and Space Marine Intercessors 400.</p>
    </div>
    <div class="faq">
      <h3>How do you group units in Dawn of War 4?</h3>
      <p>You can multi-select squads and assign them to control groups in-game (Ctrl + number). On this site the roster can be filtered by faction, and units are grouped by type — line infantry, melee and jump infantry, ranged specialists, walkers, vehicles, constructs, commanders and monsters. See the <a href="/build-order/">build order</a> page for which units common openers build toward.</p>
    </div>
  </section>
"""

home_js = """<script>
(function(){
  var chips = document.getElementById('chips');
  var q = document.getElementById('q');
  var rows = Array.prototype.slice.call(document.querySelectorAll('#tb tr'));
  var count = document.getElementById('count');
  var active = '';
  function apply(){
    var term = (q.value || '').toLowerCase().trim();
    var shown = 0;
    rows.forEach(function(r){
      var okf = !active || r.getAttribute('data-f') === active;
      var okq = !term || r.getAttribute('data-k').indexOf(term) > -1;
      var ok = okf && okq;
      r.classList.toggle('hide', !ok);
      if(ok) shown++;
    });
    count.textContent = 'Showing ' + shown + ' of ' + rows.length + ' units';
  }
  chips.addEventListener('click', function(e){
    if(e.target.tagName !== 'BUTTON') return;
    Array.prototype.forEach.call(chips.querySelectorAll('button'), function(b){ b.classList.remove('on'); });
    e.target.classList.add('on');
    active = e.target.getAttribute('data-f');
    apply();
  });
  q.addEventListener('input', apply);
})();
</script>"""

home_html = page(
    "Dawn of War 4 Units — Full Roster, Stats & Types (2026)",
    "Every Dawn of War 4 unit by faction: Space Marines, Orks, Necrons and Adeptus Mechanicus. Filterable roster with unit types, roles and confirmed stats.",
    BASE + "/",
    home + home_js,
)
home_html = home_html.replace(
    '<link rel="canonical"',
    '<meta name="google-site-verification" content="LRTWnyP-r-KyPCvdI5odzV0N4TjOH0VV7CWzH84ohv0" />\n<link rel="canonical"',
    1,
)

with open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8") as f:
    f.write(home_html)

# ---------------------------------------------------------------------------
# FACTION PAGES
# ---------------------------------------------------------------------------
for key in UNIT_ORDER:
    fc = FACTIONS[key]
    units = fc["units"]
    rows = table_rows(units, with_cost=(key == "necrons"), show_faction=False)

    faq_html = "\n".join(
        '<div class="faq"><h3>%s</h3><p>%s</p></div>' % (esc(q), esc(a))
        for (q, a) in fc["faqs"]
    )

    cost_col = "<th>Dominion cost</th>" if key == "necrons" else ""
    table_html = '<table>\n      <thead><tr><th>Unit</th><th>Type</th><th>Role &amp; notes</th>%s</tr></thead>\n      <tbody>\n%s\n      </tbody>\n    </table>' % (cost_col, rows)

    other_cards = []
    for k2 in UNIT_ORDER:
        if k2 == key:
            continue
        other_cards.append('<a class="card" href="/%s/"><b>%s units</b><span>%s units</span></a>' % (k2, esc(FACTIONS[k2]["name"]), esc(FACTIONS[k2]["count_word"])))
    other_cards.append('<a class="card" href="/"><b>All Dawn of War 4 units</b><span>Full 70-unit roster</span></a>')
    other_cards.append('<a class="card" href="/build-order/"><b>Build orders</b><span>Openers for all four factions</span></a>')

    body = """
  <nav class="crumbs" aria-label="Breadcrumb"><a href="/">Dawn of War 4 units</a> / %s</nav>
  <h1>%s</h1>
  <p class="lede">%s</p>

  <div class="fresh">
    <div><b>Data checked 27 December 2026.</b> Roster compiled from KING Art's faction deep dives, Wargamer, GameWatcher and MGN (checked 18 December 2026). Costs, HP and build requirements from the community stat database at wikitactics (updated 21 December 2026). Patch changes from KING Art's official Patch 1 and Patch 2 notes.</div>
  </div>

  <section>
    <h2>%s units (%s)</h2>
    %s
  </section>

  <section id="stats">
    <h2>%s unit costs, stats and requirements</h2>
    %s
    <p>Community stat database figures (wikitactics, updated 21 December 2026), sorted alphabetically. KING Art has not published an official stat sheet; "Req" is Requisition. Values change with patches — verify in game before acting on a number.</p>
  </section>

  <section id="patch">
    <h2>%s patch changes</h2>
    %s
  </section>

  <section>
    <h2>%s</h2>
    %s
  </section>

  <section>
    <h2>%s</h2>
    %s
  </section>

  <section>
    <h2>Other factions</h2>
    <div class="cards">
      %s
    </div>
  </section>

  <section>
    <h2>%s FAQ</h2>
    %s
  </section>
""" % (
        esc(fc["plural"]),
        esc(fc["h1"]),
        esc(fc["lede"]),
        esc(fc["name"]),
        esc(fc["count_word"]),
        table_html,
        esc(fc["name"]),
        stats_table(key),
        esc(fc["name"]),
        PATCH_BY_FACTION[key],
        esc(fc["mech_title"]),
        fc["mech"],
        esc(fc["extra_title"]),
        fc["extra"],
        "\n      ".join(other_cards),
        esc(fc["name"]),
        faq_html,
    )

    out = page(fc["title"], fc["desc"], "%s/%s/" % (BASE, key), body)
    d = os.path.join(ROOT, key)
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, "index.html"), "w", encoding="utf-8") as f:
        f.write(out)

# ---------------------------------------------------------------------------
# BUILD ORDER PAGE
# ---------------------------------------------------------------------------
build = """
  <nav class="crumbs" aria-label="Breadcrumb"><a href="/">Dawn of War 4 units</a> / Build order</nav>
  <h1>Dawn of War 4 Build Order</h1>
  <p class="lede">Dawn of War 4 build orders for all four factions after Patch 2: step-by-step openers with costs, the units each one builds toward, and what Patch 1 and Patch 2 changed.</p>

  <div class="fresh">
    <div><b>Checked against Patch 2 (17 December 2026) · page updated 27 December 2026.</b> Step-by-step openers summarised from OutputLag's Patch 2 build-order guide; other community openers from DoW4Builds. Costs are current skirmish/multiplayer values from the community stat database. Build orders go out of date with patches — verify before acting.</div>
  </div>

  <section>
    <h2>What a build order is in Dawn of War 4</h2>
    <p>A build order is the fixed opening few minutes of a match: which structure goes down first, which squads follow, and when the commander arrives. In Dawn of War 4 it covers the first one to two minutes — before the game becomes reactive — and is usually labelled <b>economic</b>, <b>timing attack</b>, <b>tech</b> or <b>all-in</b>.</p>
  </section>

  <section>
    <h2>Common openers by faction</h2>
    <table>
      <thead><tr><th>Faction</th><th>Opener</th><th>Style</th><th>What it does</th></tr></thead>
      <tbody>
        <tr><td class="u">Space Marines</td><td>Barracks First into Captain</td><td class="ctr">Economic</td><td>Chapel Barracks first, then three infantry squads, then the Captain.</td></tr>
        <tr><td class="u">Space Marines</td><td>Early Barracks Infantry Push</td><td class="ctr">Timing</td><td>Three squads on one objective early; Assault Intercessors break up the fight. Best on small maps.</td></tr>
        <tr><td class="u">Space Marines</td><td>Outrider All-In</td><td class="ctr">All-in</td><td>Outriders plus Chaplain — a gamble opener.</td></tr>
        <tr><td class="u">Orks</td><td>Boyz into Early Beastboss</td><td class="ctr">Economic</td><td>Gets Boyz on the map fast, trades for Waaagh!, then brings in the Beastboss.</td></tr>
        <tr><td class="u">Orks</td><td>Doom Snagga</td><td class="ctr">Timing</td><td>A rush and pressure opener built around Beast Snaggas.</td></tr>
        <tr><td class="u">Necrons</td><td>Fast Tomb Citadel II into Skorpekh Lord</td><td class="ctr">Tech</td><td>Rush the second Citadel tier; a commander by about the one-minute mark, done around 2:00 for roughly 170 Dominion.</td></tr>
        <tr><td class="u">Necrons</td><td>Convergence Economy into Skorpekh Lord or Citadel II</td><td class="ctr">Economic</td><td>Beginner-friendly: drop cheap Convergences of Dominion first, then tech.</td></tr>
        <tr><td class="u">Adeptus Mechanicus</td><td>Noosphere Opener into Kataphron Destroyers</td><td class="ctr">Economic</td><td>Build the Noosphere network early, then Kataphron Destroyers as the first heavy unit (about 65 Power).</td></tr>
        <tr><td class="u">Adeptus Mechanicus</td><td>Vanguard Swarm into Ruststalkers</td><td class="ctr">Timing</td><td>Five Skitarii Vanguard squads take the map while Ruststalkers soak melee.</td></tr>
      </tbody>
    </table>
    <p>These are the shapes, not the full step lists: timings and exact order change with each patch. The source site below keeps the detailed versions.</p>
  </section>

  <section>
    <h2>How to pick an opener</h2>
    <ul>
      <li><b>Economic</b> — safest default: more income, later army. Good if you expect a long game.</li>
      <li><b>Timing attack</b> — hits before the opponent's tech does. Needs the map and the matchup to cooperate.</li>
      <li><b>Tech</b> — rushes a tier or a specific unit; the fastest way to a commander or a big walker.</li>
      <li><b>All-in</b> — one shot. If it fails you are behind; use sparingly.</li>
    </ul>
    <p>For a first look at the unit each opener builds towards, see the <a href="/">full Dawn of War 4 unit roster</a>.</p>
  </section>

  <section id="detailed">
    <h2>Step-by-step build orders after Patch 2</h2>
    <p>These four openers are current for Patch 2 (17 December 2026) and assume a standard 1v1 skirmish or ranked match. Timings are targets, not stopwatch marks: a lost fight or a large map moves every step later. Summarised from <a href="https://outputlag.com/guides/dawn-of-war-4-build-orders/" rel="nofollow noopener" target="_blank">OutputLag's Patch 2 build-order guide</a>, with costs cross-checked against the community stat database.</p>

    <h3>Space Marines: Chapel Barracks first, then Auspex Shrines</h3>
    <p>You start with the Chapter Keep, two Tarantula Turrets and one Infiltrator Squad. That Infiltrator beats every other faction's starting unit one on one apart from Necron Scarabs, so it can leave the base alone. Space Marine infantry costs 350–450 Requisition per squad, so every purchase has to do something.</p>
    <div class="tw"><table class="steps">
      <thead><tr><th>Step</th><th>Action</th><th>Cost</th></tr></thead>
      <tbody>
        <tr><td>0:00</td><td>Send Infiltrators to the nearest Requisition Point and shift-queue two more; build the Chapel Barracks.</td><td>200 Requisition</td></tr>
        <tr><td>Barracks done</td><td>Queue the three free researches: Take And Hold, Enhanced Physiology, Vanguard Tactics.</td><td>Free</td></tr>
        <tr><td>Under 1:00</td><td>First Intercessor or Assault Intercessor Squad.</td><td>400 Requisition</td></tr>
        <tr><td>Next</td><td>Auspex Shrine I on your safest Requisition Point.</td><td>50 Requisition + 15 Power</td></tr>
        <tr><td>Next</td><td>Strategium, then Not One Backwards Step if you went Assault Intercessors.</td><td>100 Requisition + 5 Power</td></tr>
        <tr><td>Repeat</td><td>Alternate one squad and one Auspex Shrine until you have three of each.</td><td>400 Req / 50 Req + 15 Power</td></tr>
        <tr><td>Then</td><td>Fully upgrade your first Power Node, add wargear or a Thunderhawk Relay, then Auspex Shrine II and the Sanctum.</td><td>Shrine II: 70 Req + 30 Power; Sanctum: 400 Req + 25 Power</td></tr>
      </tbody>
    </table></div>
    <p><b>Transitions:</b> Armoury (400 Requisition + 45 Power) into Outrider Squads (450 Req + 15 Power each) is the aggressive option — two or three Outriders plus the Chaplain hit retreating squads and buildings hard, but bikes fall off later. Since Patch 2, Armoury into Redemptor Dreadnought (550 Req + 65 Power) is the strong heavy transition, especially against Necrons. Turn on auto-reinforce by right-clicking a squad's reinforce button so veteran squads stay topped up. Research order: Take And Hold first if the Barracks finishes early; Enhanced Physiology if most points are already taken; Vanguard Tactics second or third either way.</p>

    <h3>Orks after Patch 2: Boyz Fort into Stormboyz and Meganobz</h3>
    <p>Orks start with a Gretchin squad and a Shoota Boyz squad. Every Ork infantry squad can put up buildings, so production goes where the fight is. Waaagh! fills from dealing damage, capturing, building Waaagh! Banners and gaining veterancy, and it gates commanders, units and research.</p>
    <div class="tw"><table class="steps">
      <thead><tr><th>Step</th><th>Action</th><th>Cost</th></tr></thead>
      <tbody>
        <tr><td>0:00</td><td>Gretchin take the closest Requisition Point; Shoota Boyz scout and contest the next one.</td><td>Starting units</td></tr>
        <tr><td>Early</td><td>Boyz Fort on the point you plan to hold, built by whichever squad is nearest.</td><td>150 Requisition</td></tr>
        <tr><td>Early</td><td>Listenin' Shack I on a safe Requisition Point (45 seconds — start it early).</td><td>100 Requisition + 10 Power</td></tr>
        <tr><td>Next</td><td>Stormboyz — hold the jump until you can land it on a ranged squad.</td><td>180 Requisition + 5 Power</td></tr>
        <tr><td>Next</td><td>Waaagh! Banners on points you can defend.</td><td>70 Requisition each</td></tr>
        <tr><td>18 Waaagh!</td><td>Meganobz, first onto the contested point.</td><td>320 Requisition + 40 Power</td></tr>
        <tr><td>Then</td><td>Beast Snagga Hut for 'Arder Armour and Squighog Boyz, or Scrap 'Eap for a Deff Dread.</td><td>Hut: 130 Req + 15 Power; Dread: 380 Req + 40 Power</td></tr>
      </tbody>
    </table></div>
    <p><b>Why Hut-first is out:</b> before Patch 2 the standard Ork opener was Beast Snagga Hut straight away into four or five Beast Snagga squads. The hut now costs 130 Requisition + 15 Power (was 100 + 5), each Snagga squad lost HP (datamine: 3,000 → 2,300) and a point of armour, and Thump Guns lost most of their bonus against vehicles and buildings. Stormboyz are 30 Requisition cheaper and Meganobz are cheaper, tougher and have an invulnerable save. A Boyz Fort costs no Power, which leaves early Power for Listenin' Shacks.</p>
    <p><b>Other Ork notes:</b> Beastboss is the cheapest commander (375 Requisition + 20 Power, 10 Waaagh!); Warboss needs 18 Waaagh!. Free Boyz at maximum Waaagh! still pay upkeep — twenty free squads drain income badly enough that you cannot afford anything good. Build a Beast Snagga Hut at some point even without Snaggas: its 'Arder Armour research is free and adds armour to every Ork infantry squad. Pick the third building from what you see — Beast Snagga Hut and Squighog Boyz (HP up from 1,500 to 2,100) chase lone squads; a Deff Dread soaks anti-infantry fire on an infantry line.</p>

    <h3>Necrons: Convergences first, Tomb Citadel II at two minutes, then Immortals</h3>
    <p>Necrons start with a Necron Warriors squad and a Canoptek Scarabs squad and pay for everything with Dominion. Dominion comes mostly from how much of the map the Power Matrix covers, and every structure must be placed inside the Matrix; captured points still matter mainly so the opponent does not get them for free.</p>
    <div class="tw"><table class="steps">
      <thead><tr><th>Step</th><th>Action</th><th>Cost</th></tr></thead>
      <tbody>
        <tr><td>0:00</td><td>Start the free Tomb Citadel research (Engrammatic Imprinting, then Territorial Imperative). Scarabs contest points; Warriors take the closest point inside the Matrix.</td><td>Free</td></tr>
        <tr><td>First minute</td><td>Two or three Convergences of Dominion (one each side of the Citadel, one in front), with a Scarab squad between every other one.</td><td>7 Dominion each; Scarabs 6</td></tr>
        <tr><td>Early</td><td>Teleport Sentry Pylons forward to cover the points your Scarabs fight over.</td><td>Free</td></tr>
        <tr><td>About 2:00</td><td>Tomb Citadel II, then Relentless Expansion research.</td><td>15 Dominion</td></tr>
        <tr><td>Then</td><td>Immortals on repeat, Protocol Relay I on captured Requisition Points, more Convergences.</td><td>Immortals 20; Relay 10</td></tr>
        <tr><td>If needed</td><td>Resurrection Gallery to bring back lost squads; Power Crucible on Power Nodes to cut unit costs.</td><td>25 / 10 Dominion</td></tr>
      </tbody>
    </table></div>
    <p><b>Necron notes:</b> keep adding Convergences until income stops rising — community testing puts the Dominion cap near 100, with returns dropping once the Matrix covers about half the map. Units reinforce faster and heal on the Matrix, so fight on your own ground. Mass Immortals (20 Dominion, Tomb Citadel II) because they handle every target type; Warriors are better as base defence and on choke points. The Skorpekh Lord (60) is the aggressive alternative to an early Citadel II, and the Chronomancer (45) is the cheaper commander. Your weakest window is the first three or four minutes before Immortals arrive: keep the army between the enemy and your Tomb Citadel. Since Patch 1, Translocation Science only teleports units inside your own Power Matrix, so older base-drop openers no longer work.</p>

    <h3>Adeptus Mechanicus: two Altars and a Skitarii swarm</h3>
    <p>AdMech starts with two Skitarii Vanguard squads and a Cybernetica Datasmith. Buildings feed the Noosphere network: a higher network level unlocks research and discounts units, so where each building is placed matters as much as what you build.</p>
    <div class="tw"><table class="steps">
      <thead><tr><th>Step</th><th>Action</th><th>Cost</th></tr></thead>
      <tbody>
        <tr><td>0:00</td><td>One Vanguard squad to a Power Node, one to a Requisition Point, then shift-queue more points.</td><td>Starting units</td></tr>
        <tr><td>0:00</td><td>Datasmith builds a War Cohort Altar linked to the Dominus Forgeshrine, then a second Altar linked to the first.</td><td>85 Requisition each</td></tr>
        <tr><td>0:00</td><td>Queue the free research at the Dominus Forgeshrine.</td><td>Free</td></tr>
        <tr><td>First Altar done</td><td>Three more Skitarii Vanguards, five in total; send them to a second Power Node.</td><td>100 Requisition each</td></tr>
        <tr><td>Second Altar done</td><td>Network level 2: queue one research in each Altar so they run in parallel.</td><td>Free</td></tr>
        <tr><td>Then</td><td>Sensoriums on safe Requisition Points, Thermic Plasma Regulators on Power Nodes.</td><td>Sensorium I: 150 Req + 10 Power; Regulator: 150 Req</td></tr>
        <tr><td>About 5:00</td><td>Omnissian Cult, then Kataphron Destroyers (ranged) or Kataphron Breachers (anti-armour).</td><td>Cult: 120 Req + 10 Power; Kataphrons: 190 Req + 15 Power</td></tr>
      </tbody>
    </table></div>
    <p><b>AdMech notes:</b> don't mass Ruststalkers any more — Patch 1 cut their damage and armour penetration, cut their damage against vehicles and structures, and raised their cost (300 Requisition + 35 Power). One or two squads to answer melee and catch retreating units still make sense. A calmer version skips the second Altar for an early Omnissian Cult and a squad of Skitarii Rangers, then goes into Kataphron Breachers. Connect everything: an Altar that is not linked to the network does not raise the network level. Use Cogitator Relays (50 Requisition) where a building will not fit, and upgrade the points closest to your base first.</p>
  </section>

  <section id="patch-impact">
    <h2>What Patch 1 and Patch 2 changed for your opener</h2>
    <div class="tw"><table>
      <thead><tr><th>Change</th><th>Patch</th><th>What it means for your build</th></tr></thead>
      <tbody>
        <tr><td>Beast Snagga Hut 100 Req + 5 Power → 130 + 15</td><td class="ctr">2</td><td>Hut-first Orks spend more Power before their first Snagga</td></tr>
        <tr><td>Beast Snagga Boyz HP 3,000 → 2,300, armour 3 → 2</td><td class="ctr">2</td><td>Snagga spam trades worse; mix in other units</td></tr>
        <tr><td>Stormboyz 210 → 180 Requisition, more HP and melee damage</td><td class="ctr">2</td><td>Boyz Fort into Stormboyz is the cheaper early pressure</td></tr>
        <tr><td>Meganobz 350 → 320 Requisition, 15% invulnerable save</td><td class="ctr">2</td><td>Buy them the moment you reach 18 Waaagh!</td></tr>
        <tr><td>Deff Dread 430 → 380 Requisition, HP 4,000 → 5,000</td><td class="ctr">2</td><td>A real answer to infantry lines</td></tr>
        <tr><td>Wurrboy 200 Req + 30 Power → 350 + 55</td><td class="ctr">2</td><td>No longer a cheap early damage pick</td></tr>
        <tr><td>Redemptor Dreadnought: more HP and damage, 10% invulnerable save, Armour of Contempt; Power 55 → 65</td><td class="ctr">2</td><td>Armoury into Redemptor is a strong Space Marine transition, especially against Necrons</td></tr>
        <tr><td>Captain (Cyrus) Instigator Bolt Rifle range 90 → 60</td><td class="ctr">2</td><td>Captain openers can no longer outrange Deathmarks</td></tr>
        <tr><td>Necron Dominion income fixed on ten 4- and 6-player maps</td><td class="ctr">2</td><td>Necrons reach their income cap faster in 2v2 and 3v3</td></tr>
        <tr><td>Deffkoptas 300 → 280, Gunwagon 500 → 450 Requisition; Eliminator range 70 → 60</td><td class="ctr">2</td><td>Game-file datamine: small cost cuts for Ork vehicles, shorter Eliminator reach</td></tr>
        <tr><td>Sicarian Ruststalkers: less damage, far less against vehicles and buildings, higher cost</td><td class="ctr">1</td><td>AdMech openers use one or two, not a wall of them</td></tr>
        <tr><td>All HQ buildings get more health</td><td class="ctr">1</td><td>Early HQ snipes and base races are harder</td></tr>
        <tr><td>Translocation Science limited to your own Power Matrix</td><td class="ctr">1</td><td>No more Necron teleport onto the enemy HQ</td></tr>
      </tbody>
    </table></div>
    <p>Figures marked as datamine come from the game files as reported by community sources; the official notes describe those changes without numbers. Full official notes: <a href="https://store.steampowered.com/news/app/2272360" rel="nofollow noopener" target="_blank">Dawn of War IV news on Steam</a>.</p>
  </section>

  <section id="matchups">
    <h2>Adjusting each opener for the matchup</h2>
    <div class="tw"><table>
      <thead><tr><th>You play</th><th>Against</th><th>Change this</th></tr></thead>
      <tbody>
        <tr><td class="u">Any faction</td><td>Necrons</td><td>Push in the first four minutes, before Tomb Citadel II and the Immortals. A slow, greedy opener lets Necrons reach their income cap and outproduce you.</td></tr>
        <tr><td class="u">Space Marines</td><td>Orks</td><td>Don't take long early fights against cheap Boyz. Give Assault Intercessors the Power Sword and Hand Flamer and wait for a two-squad advantage before committing.</td></tr>
        <tr><td class="u">Space Marines</td><td>Adeptus Mechanicus</td><td>Their weak point is melee. A second Infiltrator plus one or two Assault Intercessors with Jump Packs breaks up Skitarii lines.</td></tr>
        <tr><td class="u">Orks</td><td>Space Marines / AdMech</td><td>Get Slugga Boyz or Stormboyz out early to jump ranged squads; keep Stormboyz behind cover until the enemy shows where their guns are.</td></tr>
        <tr><td class="u">Adeptus Mechanicus</td><td>Orks</td><td>Orks bring numbers: match them with more Skitarii and a second Ruststalker squad before upgrading points.</td></tr>
        <tr><td class="u">Necrons</td><td>Orks</td><td>Four or five Scarab squads work well — they kill Gretchin and keep Boyz from capturing.</td></tr>
        <tr><td class="u">Necrons</td><td>Adeptus Mechanicus</td><td>Ruststalkers punish badly placed Warriors and Immortals. Fight under your Sentry Pylons until your army is bigger.</td></tr>
      </tbody>
    </table></div>
  </section>

  <section id="rules">
    <h2>Rules every Dawn of War 4 opener depends on</h2>
    <ul>
      <li><b>Research is free.</b> It costs no resources, only time. Each building researches one item at a time, and two buildings research in parallel — spread the queue.</li>
      <li><b>Research time does not grow.</b> Each research takes the time on its tooltip however much you have already finished.</li>
      <li><b>Upkeep is real.</b> Every squad drains Requisition per minute — an Assault Intercessor Squad costs 32 a minute. Idle units starve your next purchase.</li>
      <li><b>Death refunds half.</b> On default settings a destroyed unit refunds half its cost, so trading a weak squad to save a veteran one is often right.</li>
      <li><b>Team games share income.</b> In 2v2 and 3v3 Requisition and Power are pooled across the team: if you earn more than an ally, part of your income goes to them, and the other way round.</li>
    </ul>
  </section>

  <section id="mistakes">
    <h2>Common mistakes that wreck a Dawn of War 4 opener</h2>
    <ul>
      <li><b>Following a launch-week Ork build.</b> The Beast Snagga Hut now costs 130 Requisition + 15 Power. Open Boyz Fort unless you have Power to spare.</li>
      <li><b>Forgetting free research.</b> Queue it the moment each building finishes; it costs nothing but a click.</li>
      <li><b>Upgrading far-away points first.</b> Shrines, Listenin' Shacks and Sensoriums belong on the points nearest your base; the defender usually wins the contested ones.</li>
      <li><b>Placing a Necron Convergence too far out.</b> Convergences are fragile — expand the Matrix only as far as your army can cover.</li>
      <li><b>Leaving the HQ open.</b> Keep your army between the enemy and your HQ; base races still decide games even after Patch 1's HQ health buff.</li>
      <li><b>Massing Ruststalkers as AdMech.</b> After Patch 1 they cost more and do little to vehicles — move into Kataphrons and the Omnissian Cult.</li>
    </ul>
  </section>

  <section>
    <h2>Dawn of War 4 build order FAQ</h2>
    <div class="faq"><h3>What is the best Space Marine build order in Dawn of War 4?</h3><p>Chapel Barracks at the start, the three free researches, an Intercessor or Assault Intercessor Squad at 400 Requisition, then alternate squads and Auspex Shrines until you have three of each. An Armoury into Outriders is the aggressive alternative.</p></div>
    <div class="faq"><h3>What is the best Ork build order after Patch 2?</h3><p>Boyz Fort into Stormboyz, Meganobz at 18 Waaagh!, then a Beast Snagga Hut or a Deff Dread depending on what the enemy builds. Opening Beast Snagga Hut first still works but costs more Power than before.</p></div>
    <div class="faq"><h3>What is the best Necron build order?</h3><p>Three Convergences of Dominion with Scarabs in between, Tomb Citadel II around two minutes, Relentless Expansion, then Immortals on repeat while you keep expanding the Power Matrix.</p></div>
    <div class="faq"><h3>What is the best Adeptus Mechanicus build order?</h3><p>Two War Cohort Altars linked to the Dominus Forgeshrine, five Skitarii Vanguard squads, network level 2 research, then Sensoriums and Thermic Plasma Regulators before the Omnissian Cult and Kataphrons.</p></div>
    <div class="faq"><h3>Does research cost resources in Dawn of War 4?</h3><p>No. All research is free and only takes time. Each building researches one item at a time.</p></div>
    <div class="faq"><h3>How do you beat Necrons in Dawn of War 4?</h3><p>Hit them early. Necrons are weakest before Tomb Citadel II and their first Immortals, roughly the first four minutes. Space Marines can also lean on the buffed Redemptor Dreadnought after Patch 2.</p></div>
  </section>

  <section>
    <h2>Where to find more build orders</h2>
    <p>The community collection at <a href="https://dow4builds.win/" rel="nofollow noopener" target="_blank">DoW4Builds</a> lists 17 build orders with full steps, contributor names and ratings, sorted by faction. The alternative openers in the table above are summarised from it. <a href="https://outputlag.com/guides/dawn-of-war-4-build-orders/" rel="nofollow noopener" target="_blank">OutputLag</a> keeps its four Patch 2 openers updated with patch changes.</p>
  </section>
"""

build_html = page(
    "Dawn of War 4 Build Order — Openers for All 4 Factions",
    "Dawn of War 4 build orders by faction: Space Marines, Orks, Necrons and Adeptus Mechanicus openers with style and what each one does. Updated December 2026.",
    BASE + "/build-order/",
    build,
)
d = os.path.join(ROOT, "build-order")
os.makedirs(d, exist_ok=True)
with open(os.path.join(d, "index.html"), "w", encoding="utf-8") as f:
    f.write(build_html)


patch = """
  <h1>Dawn of War 4 Patch Notes &amp; Development Updates</h1>
  <p class="lede">Every official balance pass, development update and roadmap message since launch, in one place: Patch 1 (10 December 2026), Patch 2 (17 December 2026), the development update of 18 December and KING Art's end-of-year message of 22 December with the 2027 roadmap.</p>

  <div class="fresh"><div><b>Page updated 27 December 2026.</b> <b>Latest: KING Art end-of-year message (22 Dec 2026).</b> 22M+ battles played since launch; multiplayer stats put Space Marines at 41.5% of picks and Necrons at the top win rate (55.5%). The 2027 roadmap, detailed in the 18 December development update, opens with <b>Crusade Mode</b> — a free content update due in the opening months of 2027. <b>Latest patch is still Patch 2 (17 Dec 2026).</b></div></div>

  <section>
    <h2>Patch index</h2>
    <table>
      <thead><tr><th>Date</th><th>Update</th><th>What changed (official summary)</th></tr></thead>
      <tbody>
        <tr><td>10 Dec 2026</td><td><b>Patch 1</b></td><td>First major patch: input responsiveness across all modes (input and unit selection, cursor-lock fix, build-menu hotkeys, numpad modifiers); faster matchmaking (wider search band, faster widening in the first three minutes, matchmaking timer, saved preferences); Multiplayer and Last Stand balance; fixes and quality-of-life changes.</td></tr>
        <tr><td>17 Dec 2026</td><td><b>Patch 2</b></td><td>Balance changes focused on the Orks and Walker units; gameplay and stability fixes; quality-of-life improvements; Painter expanded with 100+ new Space Marine decals.</td></tr>
        <tr><td>18 Dec 2026</td><td><b>Development Update</b></td><td>Post-launch priorities plus the 2027 roadmap: Crusade Mode (free, early 2027), multiplayer pings, spectator mode, replays, new maps, new commanders for Last Stand and Crusade, map packs, Mission Editor, Blood Ravens Story Prologue and the AFTERMATH campaign expansion.</td></tr>
        <tr><td>22 Dec 2026</td><td><b>KING Art end-of-year message</b></td><td>22M+ battles and 2.7M Painter uses since launch; multiplayer faction stats; the team is exploring content beyond the Year 1 Expansion with Games Workshop and Deep Silver.</td></tr>
      </tbody>
    </table>
    <p>Official notes: <a href="https://store.steampowered.com/news/app/2272360" rel="nofollow noopener" target="_blank">Dawn of War IV news on Steam</a>. This page is an unofficial summary.</p>
  </section>

  <section>
    <h2>Patch 2 in detail — Orks, Walkers and the Painter</h2>
    <p>Patch 2 introduces further gameplay balancing changes, with a particular focus on the Orks and Walker units, alongside gameplay and stability fixes and quality-of-life improvements. The official notes describe the changes; figures marked <em>datamine</em> come from the game files as reported by community sources.</p>
    <h3>Orks</h3>
    <ul>
      <li><b>Beast Snagga Boyz</b> — fixed Thump Guns dealing more damage than intended against vehicles and structures; reduced HP (<em>datamine:</em> 3,000 → 2,300); reduced armour (3 → 2); increased experience required for veterancy levels.</li>
      <li><b>Squighog Riders</b> — increased HP (1,500 → 2,100); increased melee damage against all targets except structures.</li>
      <li><b>Stormboyz</b> — reduced Requisition cost (210 → 180); increased HP; increased melee damage.</li>
      <li><b>Meganobz</b> — increased HP; added an Invulnerable Save (15%).</li>
      <li><b>Deff Dread</b> — increased HP (4,000 → 5,000) and melee damage; reduced Requisition cost (430 → 380); increased Big Shoota and Kustom Mega-Blasta damage.</li>
      <li><b>Gorkanaut</b> — increased HP, melee damage and Mega Shoota ranged damage.</li>
      <li><b>Wurrboy</b> — increased Requisition and Power costs (200/30 → 350/55).</li>
      <li><b>Gorgutz / Warboss</b> — Shokk Rifle adjusted to match its tooltip: significantly reduced overall damage, increased damage against vehicles and monsters, reduced damage against structures. Kustom Mega-Blasta: increased overall damage and increased damage against vehicles and structures.</li>
      <li><b>Beast Snagga Hut</b> — increased Requisition and Power costs (100/5 → 130/15).</li>
    </ul>
    <p>Also found in the patch 2 game files by community datamines but not itemised in the official notes: Deffkoptas 300 → 280 Requisition, Gunwagon 500 → 450 Requisition, Eliminator Squad range 70 → 60.</p>
    <h3>Space Marines</h3>
    <ul>
      <li><b>Redemptor Dreadnought</b> — increased HP, melee damage, Macro Plasma Incinerator and Heavy Onslaught Gatling damage, and Heavy Flamer range; increased Power cost (55 → 65); added an Invulnerable Save (10%) and Armour of Contempt (gained when killing an enemy unit or reaching a new veterancy level); fixed the Heavy Onslaught Gatling variant moving too close to its target on an attack order.</li>
      <li><b>Invictor Warsuit</b> — increased HP, melee damage and Twin Ironhail Autocannon damage; added Armour of Contempt (same trigger).</li>
      <li><b>Cyrus / Captain</b> — reduced Instigator Bolt Rifle range (90 → 60); increased Combi-Plasma ability cooldown.</li>
    </ul>
    <h3>Necrons</h3>
    <ul>
      <li><b>Canoptek Wraiths</b> — reduced Invulnerable Save.</li>
      <li><b>Deathmarks</b> — reduced ranged damage; increased accuracy.</li>
      <li><b>Necron Dominion income</b> — fixed income lower than intended on Ruin's Promise, Silent Desolation, Factory Assault, Machine District, Hivehold, Bad Zones, Cold Haven and Shattered Edifice (4 players) and Scarred Land and Labyrinth of Steel (6 players); slightly reduced Dominion income on Shattered Edifice (4 players) to match similar maps.</li>
    </ul>
    <h3>Adeptus Mechanicus</h3>
    <ul>
      <li><b>Kataphron Destroyers</b> — increased Flamer range.</li>
    </ul>
    <h3>Painter, Maelstrom, Last Stand and QoL</h3>
    <ul>
      <li><b>Painter:</b> over 100 new Space Marine decals, including emblems from chapters tied to the upcoming Astartes II animation — Retributors, Blood Angels, Scythes of the Emperor, Sons of Medusa and Mortifactors — plus Carcharodons, Raptors, Flesh Tearers, Black Dragons and Iron Snakes.</li>
      <li><b>Maelstrom:</b> reduced Victory Points needed to win (e.g. 2 players 250 → 150, 4 players 500 → 300, 6 players 750 → 450) and adjusted objective escalation timing, so objective control is a more viable route to victory.</li>
      <li><b>Gameplay &amp; camera options:</b> unit silhouettes when obscured, camera acceleration, instant minimap move, minimap rotation lock; audio options for Shouts/Radio, Guttural and Dialogue voices, main-menu music faction and mute-on-unfocus; an optional in-game match timer.</li>
      <li><b>Last Stand:</b> fixed Necron teleportation being restricted to the Power Matrix; fixed Wargear effects not applying after a Hero died (Technoarcheologist, Warboss and Captain items).</li>
      <li><b>Fixes:</b> fixed an issue allowing players to recruit more than one Hero or C'tan Shard; fixed the Ork Stratagem 'Dakka! Dakka! Dakka!' not applying its effects; fixed the Ork AI not recruiting Mekguns; fixed a Necron teleportation shader crash on certain graphics cards.</li>
    </ul>
  </section>

  <section>
    <h2>Patch 1 in detail — input, matchmaking, balance</h2>
    <ul>
      <li><b>Input responsiveness:</b> improved input and unit selection to reduce input delay in all modes, including multiplayer and co-op; fixed mouse cursor locking in fullscreen; fixed the Build Menu hotkey when the Stratagem, Wargear or Structure menu was selected; fixed modifier keys affecting number-pad control groups; fixed hotkey icons.</li>
      <li><b>Matchmaking:</b> shorter searches for players in a similar rating band — wider starting tolerance, faster widening in the first three minutes, a matchmaking timer, saved preferences, chat after a match, and return to the Multiplayer or Ranked tab after a match.</li>
      <li><b>Units:</b> Sicarian Ruststalkers kept their assassin role but became less effective against vehicles and structures and more expensive in numbers — reduced overall damage, reduced armour penetration, reduced damage against vehicles and structures, increased Requisition and Power costs (datamine: 240 Req + 18 Power → 300 Req + 35 Power).</li>
      <li><b>Structures:</b> increased maximum HP for the HQ buildings — Chapter Keep, Mega Bossbunka, Dominus Forgeshrine and Tomb Citadel (all tiers).</li>
      <li><b>Stratagems:</b> shorter anticipation timer across all stratagems; Translocation Science can now only teleport units inside a friendly Power Matrix; Gravity Pulse cooldown increased; Precognition no longer costs Command Points.</li>
      <li><b>Last Stand:</b> increased damage bonuses on several Wargear items (Captain, Chaplain, Chronomancer and Warboss items) to make Commander-focused builds more competitive with Companion-heavy builds; fixed Wargear effects not applying as described for the Warboss, Captain and Technoarcheologist.</li>
      <li><b>Other:</b> fixed a stability issue from extensive use of the Necron Reserve; fixed Photo Mode scene loading in Orbit mode and the Focus Depth setting.</li>
    </ul>
  </section>

  <section>
    <h2>Development Update — the 2027 roadmap</h2>
    <p>The 18 December update sets out what comes in 2027. In the opening months: <b>Multiplayer Pings, Spectator Mode and Replays</b>, plus new maps. The headline is <b>Crusade Mode</b> — a substantial free content update described as "a whole new way to experience Dawn of War IV".</p>
    <p>Across the rest of the year: new playable Commanders for Last Stand and Crusade, additional map packs and the Mission Editor. As part of the <b>Year 1 Expansion</b>, the story continues with the <b>Blood Ravens Story Prologue</b> and the <b>AFTERMATH</b> campaign expansion. An updated Year 1 roadmap is promised for the new year.</p>
    <p>The team's stated priorities alongside new content: performance optimisation (especially loading times), stability, battlefield responsiveness, unit behaviour, gameplay balancing and fair play in online matches.</p>

    <h3>KING Art end-of-year message (22 Dec 2026) — the numbers</h3>
    <p>More than <b>22 million battles</b> have been played across Kronus, and the Painter has been used over <b>2.7 million times</b>. The studio says the launch "opens up some very exciting possibilities" and that it is exploring, with Games Workshop and Deep Silver, where to take the game beyond the Year 1 Expansion.</p>
    <table>
      <thead><tr><th>Faction (multiplayer, launch to Patch 2)</th><th>Pick rate</th><th>Win rate</th></tr></thead>
      <tbody>
        <tr><td>Space Marines</td><td>41.5%</td><td>50.5%</td></tr>
        <tr><td>Necrons</td><td>21.9%</td><td><b>55.5%</b> (highest)</td></tr>
        <tr><td>Orks</td><td>19.3%</td><td>44.5%</td></tr>
        <tr><td>Adeptus Mechanicus</td><td>17.3%</td><td>48.0%</td></tr>
      </tbody>
    </table>
    <p>The studio adds that faction-wide win rates only tell part of the story: Necrons perform especially well in mid-length battles, Adeptus Mechanicus in longer ones, while Ork win rates fall as battles go on. Space Marine win rates stay consistent across battle lengths, and individual Commanders differ widely within the same faction.</p>
  </section>

  <section>
    <h2>What this means for the unit pages</h2>
    <p>The rosters on this site were compiled from launch-window sources (checked 18 December 2026) and the per-unit costs and HP come from the community stat database (updated 21 December 2026). Patch 1 and Patch 2 changes are listed on each <a href="/">faction page</a> and in the patch sections above, but the stat tables are not re-derived from the game files after every patch. Check the official patch notes before acting on a specific number.</p>
  </section>

  <section>
    <h2>Questions</h2>
    <div class="faq"><h3>What is the latest Dawn of War 4 patch?</h3><p>Patch 2, released 17 December 2026. It focuses on Orks and Walker balance, with fixes, quality-of-life changes and 100+ new Space Marine decals for the Painter. Since then KING Art has published a development update (18 December) and an end-of-year message (22 December) — no Patch 3 yet.</p></div>
    <div class="faq"><h3>When is Crusade Mode coming to Dawn of War 4?</h3><p>In the opening months of 2027, as a free content update. KING Art says it will show the mode in more detail in the coming weeks, alongside an updated Year 1 roadmap.</p></div>
    <div class="faq"><h3>Which faction wins most in Dawn of War 4 multiplayer?</h3><p>Necrons, with a 55.5% win rate from launch to Patch 2 (on a 21.9% pick rate). Space Marines are the most-picked faction at 41.5% (50.5% win rate), Orks sit at 44.5% and Adeptus Mechanicus at 48.0%.</p></div>
    <div class="faq"><h3>Where are the official patch notes?</h3><p>On the game's Steam news hub: <a href="https://store.steampowered.com/news/app/2272360" rel="nofollow noopener" target="_blank">store.steampowered.com/news/app/2272360</a>. This page is a fan summary.</p></div>
    <div class="faq"><h3>Did Patch 2 change the Orks?</h3><p>Yes — Orks and Walker units were the focus of Patch 2's balance changes.</p></div>
    <div class="faq"><h3>What are the new Painter decals?</h3><p>100+ Space Marine decals, including Retributors, Blood Angels, Scythes of the Emperor, Sons of Medusa and Mortifactors (Astartes II chapters), plus Carcharodons, Raptors, Flesh Tearers, Black Dragons and Iron Snakes.</p></div>
  </section>
"""

patch_html = page(
    "Dawn of War 4 Patch Notes & 2027 Roadmap — Patch 1, Patch 2",
    "Dawn of War 4 patch notes and roadmap: Patch 1 (10 Dec), Patch 2 (17 Dec), the 18 Dec dev update and 22 Dec message — Crusade Mode early 2027, faction stats, decals.",
    BASE + "/patch-notes/",
    patch,
)
_d = os.path.join(ROOT, "patch-notes")
os.makedirs(_d, exist_ok=True)
with open(os.path.join(_d, "index.html"), "w", encoding="utf-8") as _f:
    _f.write(patch_html)

# ---------------------------------------------------------------------------
# LEGAL PAGES: about / contact / privacy-policy
# ---------------------------------------------------------------------------
LEGAL_CSS = """
.legal h2{font-size:19px;margin:28px 0 8px}
.legal p,.legal li{font-size:15.5px}
.legal ul{padding-left:20px;margin-bottom:12px;color:var(--muted)}
.legal .updated{font-size:13px;color:var(--muted);margin-bottom:18px}
.legal .box{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:16px 18px;margin:16px 0}
.legal-links a{color:var(--accent);text-decoration:none}
"""

_L_EMAIL = "a395632882@gmail.com"
_L_UPD = "27 December 2026"

_about = """  <nav class="crumbs" aria-label="Breadcrumb"><a href="/">Dawn of War 4 units</a> / About</nav>
  <h1>About Dawn of War 4 Units</h1>
  <p class="updated">Last updated: """ + _L_UPD + """</p>
  <p><b>Dawn of War 4 Units</b> is an unofficial fan-made unit database for <b>Warhammer 40,000: Dawn of War IV</b> (PC, released 3 December 2026 by KING Art and Deep Silver). Use it to see the full roster for every launch faction and filter it by unit type and role.</p>
  <h2>What is on the site</h2>
  <ul>
    <li>The 70 combat units and commanders named across the four launch armies: Space Marines, Orks, Necrons and Adeptus Mechanicus.</li>
    <li>Four faction pages with dedicated rosters, per-unit costs, HP and build requirements from the community stat database, official patch changes, and faction mechanics as described by the developer.</li>
    <li>A build-order page with step-by-step openers for all four factions after Patch 2, plus the community's alternative openers.</li>
  </ul>
  <h2>Where the data comes from</h2>
  <p>Unit names, roles and notes are compiled from KING Art's faction deep dives and Steam announcements, Wargamer's unit roster, GameWatcher's unit pages and MGN's units list. Costs, HP and build requirements come from the community stat database at dawnofwar4.wikitactics.com (updated 21 December 2026), a player-compiled read of the in-game data. Patch changes come from KING Art's official Patch 1 (10 December) and Patch 2 (17 December) notes, with community datamine figures marked where the official notes give no number. Build orders are summarised from OutputLag and DoW4Builds and credited on that page. KING Art has not released an official stat sheet; nothing here is estimated or invented, but numbers move with patches — verify in game. Data was last checked 27 December 2026.</p>
  <h2>Who runs this site</h2>
  <p>This is an independent fan project. It is <b>not affiliated with, sponsored by or endorsed by</b> KING Art, Deep Silver, Games Workshop, Sega or any of their partners. Warhammer 40,000, Dawn of War and all related names are trademarks of their respective owners. See the <a href="/privacy-policy/">Privacy Policy</a> or <a href="/contact/">contact us</a>.</p>
"""

_contact = """  <nav class="crumbs" aria-label="Breadcrumb"><a href="/">Dawn of War 4 units</a> / Contact</nav>
  <h1>Contact</h1>
  <p class="updated">Last updated: """ + _L_UPD + """</p>
  <p>Email is the best way to reach the site:</p>
  <div class="box"><b>Email:</b> <a href="mailto:""" + _L_EMAIL + """">""" + _L_EMAIL + """</a></div>
  <h2>Corrections</h2>
  <p>If a unit, type, role or Dominion cost is wrong or missing, send the page URL, what should change, and a public source. Corrections with a source are handled first.</p>
  <h2>Copyright and removal requests</h2>
  <p>If you own content that appears on this page and want it changed or removed, email the address above with the URL and a short description. Valid requests are handled promptly.</p>
  <h2>Game support</h2>
  <p>This is a fan site and cannot help with purchases, refunds, bugs or account problems. For those, use KING Art's or Steam's official support channels.</p>
  <p>See also: <a href="/about/">About</a> · <a href="/privacy-policy/">Privacy Policy</a></p>
"""

_privacy = """  <nav class="crumbs" aria-label="Breadcrumb"><a href="/">Dawn of War 4 units</a> / Privacy Policy</nav>
  <h1>Privacy Policy</h1>
  <p class="updated">Last updated: """ + _L_UPD + """</p>
  <p>This Privacy Policy explains how information is handled when you use Dawn of War 4 Units at <a href=\"""" + BASE + """/\">""" + BASE.replace("https://", "") + """</a> (the "Site"). By using the Site you agree to this policy.</p>
  <h2>1. What we collect</h2>
  <p><b>We do not require an account and do not ask for your name or email address.</b> The faction filter and search run entirely in your browser; what you type is not sent to us or stored by us.</p>
  <p>Our hosting provider (Cloudflare) processes standard technical data such as IP address, browser user agent, requested URL and timestamp in server logs for security, abuse prevention and aggregate traffic measurement.</p>
  <h2>2. Cookies</h2>
  <p>We do not set first-party cookies for accounts, analytics or tracking. Cloudflare may set strictly necessary security cookies to keep the Site safe.</p>
  <p>We also use Cloudflare Web Analytics, a cookieless measurement service that does not set cookies or collect personal identifiers; it reports aggregate visits, page views and performance.</p>
  <h2>3. Advertising (Google AdSense and partners)</h2>
  <p>The Site is free to use and may be supported by advertising. Third-party vendors, including <b>Google</b>, use cookies to serve ads based on a user's prior visits to this website or other websites.</p>
  <ul>
    <li>Google's use of advertising cookies enables it and its partners to serve ads to you based on your visit to this Site and/or other sites on the Internet.</li>
    <li>You may opt out of personalised advertising by visiting <a href="https://www.google.com/settings/ads" rel="nofollow noopener" target="_blank">Google Ads Settings</a>.</li>
    <li>You can also opt out of some third-party vendors' use of cookies for personalised advertising at <a href="https://www.aboutads.info/choices/" rel="nofollow noopener" target="_blank">aboutads.info</a> or <a href="https://www.youronlinechoices.eu/" rel="nofollow noopener" target="_blank">youronlinechoices.eu</a> (EEA).</li>
    <li>Where required by law (EEA/UK), a consent prompt is shown before non-essential cookies are used; you can change your choice at any time.</li>
  </ul>
  <h2>4. Links to other sites</h2>
  <p>The Site links to Steam, community sites and other third parties. We are not responsible for their content or privacy practices; their own policies apply.</p>
  <h2>5. Your rights</h2>
  <p>Depending on where you live, you may have rights to access, correct or delete personal data held about you (for example under GDPR or the CCPA). We do not sell personal information. We hold no accounts or profiles; to make a request email <a href="mailto:""" + _L_EMAIL + """">""" + _L_EMAIL + """</a>.</p>
  <h2>6. Children</h2>
  <p>The Site is a general-audience information resource and is not directed at children under 13 (or under 16 in the EEA/UK). We do not knowingly collect personal information from children.</p>
  <h2>7. Changes to this policy</h2>
  <p>We may update this policy; the "Last updated" date will change and the revised version takes effect when posted.</p>
  <h2>8. Contact</h2>
  <p>Questions about this policy: <a href="mailto:""" + _L_EMAIL + """">""" + _L_EMAIL + """</a>. See also <a href="/about/">About</a> and <a href="/contact/">Contact</a>.</p>
"""

_terms = """<nav class="crumbs" aria-label="Breadcrumb"><a href="/">Dawn of War 4 units</a> / Terms</nav>
  <h1>Terms of Use</h1>
  <p class="updated">Last updated: 17 December 2026</p>
  <h2>1. Acceptance</h2>
  <p>By using Dawn of War 4 Units (the "Site") you agree to these Terms. If you do not agree, do not use the Site.</p>
  <h2>2. Independent fan site</h2>
  <p>The Site is an unofficial, fan-made unit database for Warhammer 40,000: Dawn of War IV. It is not affiliated with, sponsored by or endorsed by KING Art, Deep Silver, Games Workshop, Sega or their partners. Warhammer 40,000, Dawn of War and related names are trademarks of their respective owners.</p>
  <h2>3. Information only, no warranty</h2>
  <p>Unit names, roles, costs and notes are compiled from public sources and reflect the date shown on each page. The game changes with patches, and no official master stat sheet exists. The Site is provided "as is" without warranties of any kind. Verify in-game before making decisions.</p>
  <h2>4. Acceptable use</h2>
  <ul>
    <li>You may use the Site for personal reference and link to its pages.</li>
    <li>You may not scrape it at scale, overload it, or attempt to disrupt it.</li>
    <li>You may not present the Site as an official KING Art or Steam resource.</li>
  </ul>
  <h2>5. Third-party links and advertising</h2>
  <p>The Site links to third-party sites and may display third-party advertising. We are not responsible for third-party content or privacy practices. See the <a href="/privacy-policy/">Privacy Policy</a>.</p>
  <h2>6. Intellectual property</h2>
  <p>The Site design, layout and original text belong to the site operator. Third-party names, marks and images remain the property of their owners. You may quote short excerpts with a link back.</p>
  <h2>7. Limitation of liability</h2>
  <p>To the fullest extent permitted by law, the site operator is not liable for any loss or damage arising from use of, or reliance on, the Site.</p>
  <h2>8. Changes</h2>
  <p>We may update these Terms; the "Last updated" date will change and the revised version takes effect when posted.</p>
  <h2>9. Contact</h2>
  <p>Questions about these Terms: <a href="mailto:a395632882@gmail.com">a395632882@gmail.com</a>. See also <a href="/about/">About</a> · <a href="/privacy-policy/">Privacy Policy</a>.</p>
"""
_legal_pages = [
    ("about", "About — Dawn of War 4 Units", "About Dawn of War 4 Units: an unofficial fan unit database for Warhammer 40,000: Dawn of War IV, its sources and disclaimer.", _about),
    ("contact", "Contact — Dawn of War 4 Units", "Contact Dawn of War 4 Units: corrections, copyright requests and everything else.", _contact),
    ("privacy-policy", "Privacy Policy — Dawn of War 4 Units", "Privacy Policy for Dawn of War 4 Units: no accounts, browser-only filters, server logs and Google advertising disclosures.", _privacy),    ("terms", "Terms of Use — Dawn of War 4 Units", "Terms of Use for Dawn of War 4 Units: an independent fan site, information only, acceptable use and limitation of liability.", _terms),
]
for _slug, _title, _desc, _body in _legal_pages:
    _out = page(_title, _desc, "%s/%s/" % (BASE, _slug), _body, css_extra=LEGAL_CSS)
    _d = os.path.join(ROOT, _slug)
    os.makedirs(_d, exist_ok=True)
    with open(os.path.join(_d, "index.html"), "w", encoding="utf-8") as _f:
        _f.write(_out)
    print("wrote legal", _slug)

# ---------------------------------------------------------------------------
# robots / sitemap / README
# ---------------------------------------------------------------------------
with open(os.path.join(ROOT, "robots.txt"), "w", encoding="utf-8") as f:
    f.write("User-agent: *\nAllow: /\n\n# AI search and assistant crawlers are welcome\nUser-agent: GPTBot\nUser-agent: OAI-SearchBot\nUser-agent: ChatGPT-User\nUser-agent: ClaudeBot\nUser-agent: Claude-SearchBot\nUser-agent: PerplexityBot\nUser-agent: Google-Extended\nUser-agent: Applebot-Extended\nUser-agent: CCBot\nUser-agent: meta-externalagent\nUser-agent: Bytespider\nAllow: /\n\nSitemap: %s/sitemap.xml\n" % BASE)

sm = ['<?xml version="1.0" encoding="UTF-8"?>']
sm.append('<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">')
sm.append('  <url><loc>%s/</loc><lastmod>2026-12-27</lastmod><changefreq>weekly</changefreq><priority>1.0</priority></url>' % BASE)
for key in UNIT_ORDER:
    sm.append('  <url><loc>%s/%s/</loc><lastmod>2026-12-27</lastmod><changefreq>weekly</changefreq><priority>0.8</priority></url>' % (BASE, key))
sm.append('  <url><loc>%s/build-order/</loc><lastmod>2026-12-27</lastmod><changefreq>weekly</changefreq><priority>0.8</priority></url>' % BASE)
sm.append('  <url><loc>%s/patch-notes/</loc><lastmod>2026-12-27</lastmod><changefreq>weekly</changefreq><priority>0.8</priority></url>' % BASE)
for _s in ["about", "contact", "privacy-policy", "terms"]:
    sm.append('  <url><loc>%s/%s/</loc><lastmod>2026-12-27</lastmod><changefreq>monthly</changefreq><priority>0.3</priority></url>' % (BASE, _s))
sm.append('</urlset>')
with open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8") as f:
    f.write("\n".join(sm) + "\n")

print("built: index.html + %d faction pages + build-order" % len(UNIT_ORDER))
print("total units:", total_units)


# ================= GEO block (added 2026-12-22) =================
# Injects FAQPage / WebSite JSON-LD into every generated page and writes llms.txt.
# Runs on every `python build.py`, so structured data and llms.txt never go stale.
import glob, html, json, re

SITE_GEO = {
    "name": "Dawn of War 4 Units",
    "tagline": "Dawn of War 4 (DoW4) unit roster, stats, types and build orders — 70 squads, vehicles, walkers, constructs and commanders across the four launch armies.",
    "facts": [
        "Dawn of War 4 is developed by KING Art; the four launch armies are Space Marines, Orks, Necrons and Adeptus Mechanicus.",
        "70 combat units and commanders are named on the roster (roster checked 18 December 2026), compiled from KING Art faction deep dives, Steam announcements, Wargamer's roster, GameWatcher and MGN.",
        "Per-unit costs (Requisition + Power, or Dominion for Necrons), build requirements, squad size and HP come from the community stat database at dawnofwar4.wikitactics.com (updated 21 December 2026); KING Art has not released an official stat sheet.",
        "Patch 2 (17 December 2026) focused on Orks and Walker units: Beast Snagga Boyz and the Beast Snagga Hut were nerfed, while Stormboyz, Squighog Boyz, Meganobz, Deff Dread and Gorkanaut were buffed; Redemptor Dreadnought and Invictor Warsuit were buffed; Kataphron Destroyer flamer range increased.",
        "Patch 1 (10 December 2026) nerfed Sicarian Ruststalkers, increased HQ structure HP, and limited the Necron Translocation Science stratagem to a friendly Power Matrix.",
        "Build orders after Patch 2: Space Marines open Chapel Barracks into three Intercessors plus Auspex Shrines; Orks open Boyz Fort into Stormboyz and Meganobz; Necrons open Convergences of Dominion, Tomb Citadel II around two minutes, then Immortals; Adeptus Mechanicus open two War Cohort Altars and five Skitarii squads before Kataphrons.",
        "KING Art's 18 December 2026 development update lists the 2027 roadmap: Crusade Mode (free, early 2027), multiplayer pings, spectator mode, replays, new maps, new Commanders for Last Stand and Crusade, map packs, the Mission Editor, the Blood Ravens Story Prologue and the AFTERMATH campaign expansion (Year 1 Expansion).",
        "KING Art's 22 December 2026 end-of-year message: 22 million+ battles played and 2.7 million+ Painter uses since launch; multiplayer pick and win rates from launch to Patch 2: Space Marines 41.5% / 50.5%, Necrons 21.9% / 55.5% (highest win rate), Orks 19.3% / 44.5%, Adeptus Mechanicus 17.3% / 48.0%.",
    ],
    "note": "Independent fan guide, not affiliated with KING Art, Deep Silver, Games Workshop, Sega or the Dawn of War franchise owners.",
}


def _geo_strip(s):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", s))).strip()


def _geo_faq_items(html_text):
    items = []
    for m in re.finditer(r'<details class="faq">\s*<summary>(.*?)</summary>\s*<p>(.*?)</p>\s*</details>', html_text, re.S):
        q, a = _geo_strip(m.group(1)), _geo_strip(m.group(2))
        if q and a:
            items.append({"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}})
    for m in re.finditer(r'<div class="faq"[^>]*>\s*<h3>(.*?)</h3>\s*<p>(.*?)</p>\s*</div>', html_text, re.S):
        q, a = _geo_strip(m.group(1)), _geo_strip(m.group(2))
        if q and a:
            items.append({"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}})
    return items


_geo_pages = []
for _f in sorted(glob.glob(os.path.join(ROOT, "**", "index.html"), recursive=True)):
    _rel = os.path.relpath(_f, ROOT).replace("\\", "/")
    if _rel.startswith("archive/") or _rel.startswith("_") or _rel.startswith("."):
        continue
    _h = open(_f, encoding="utf-8").read()
    _slug = "" if _rel == "index.html" else _rel[:-len("/index.html")]
    _t = re.search(r"<title>(.*?)</title>", _h, re.S)
    _d = re.search(r'<meta name="description" content="(.*?)">', _h, re.S)
    _title = html.unescape(_t.group(1)).strip() if _t else _slug
    _desc = html.unescape(_d.group(1)).strip() if _d else ""
    _geo_pages.append((_slug, _title, _desc))
    if "application/ld+json" in _h:
        continue
    _blocks = []
    if _slug == "":
        _blocks.append({"@context": "https://schema.org", "@type": "WebSite", "name": SITE_GEO["name"],
                        "url": BASE + "/", "description": _desc, "inLanguage": "en"})
    _faqs = _geo_faq_items(_h)
    if _faqs:
        _blocks.append({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": _faqs})
    if _blocks:
        _ld = "\n".join('<script type="application/ld+json">%s</script>'
                        % json.dumps(b, ensure_ascii=False).replace("</", "<\\/") for b in _blocks)
        _h = _h.replace("</head>", _ld + "\n</head>", 1)
        open(_f, "w", encoding="utf-8", newline="\n").write(_h)

# ---- llms.txt ----
_ll = ["# " + SITE_GEO["name"], "", "> " + SITE_GEO["tagline"], "", "Key facts:", ""]
_ll += ["- " + x for x in SITE_GEO["facts"]]
_ll += ["", "## Pages", ""]
for _slug, _title, _desc in _geo_pages:
    _url = BASE + ("/" if _slug == "" else "/%s/" % _slug)
    _ll.append("- [%s](%s): %s" % (_title, _url, _desc))
_ll += ["", "## Notes", "",
        "- " + SITE_GEO["note"],
        "- Every page carries FAQPage JSON-LD mirrored from its visible FAQ; the home page also carries WebSite JSON-LD.",
        "- Rebuild: python build.py regenerates pages, sitemap.xml, JSON-LD and this llms.txt."]
with open(os.path.join(ROOT, "llms.txt"), "w", encoding="utf-8", newline="\n") as _lf:
    _lf.write("\n".join(_ll) + "\n")
print("GEO: JSON-LD injected, llms.txt written (%d pages)" % len(_geo_pages))
