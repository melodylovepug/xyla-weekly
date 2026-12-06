# Xyla Weekly 🧸

Short, tappable weekly baby-development packs, in **English and 简体中文**. Static HTML/CSS/vanilla JS, no build step. Hosted on GitHub Pages.

**Rule (until Nov 26, 2026):** every page shipped in both Simplified Chinese and English. **Since Nov 26, 2026, every new page is English only** (no Chinese version): lock it with `<html lang="en" data-site-lang="en">` (hides the toggle) and give the JSON only an `en` block; app.js falls back to `en` everywhere (`d[lang] || d.en`), including the home-page list in 中文 mode. Older bilingual pages stay as they are.

**Privacy:** this repo is public. First name only, no birth date, addresses, photos, or private links.

## How it works
- `index.html`: home page with a compact 中文 / English toggle (top right, same as week pages). Lists weeks from `weeks/weeks.json`.
- `week-XX.html`: tiny stub page with `<body data-week="week-XX">` (and a small 中文/English toggle in the header).
- `weeks/week-XX.json`: that week's content, both languages side by side.
- `assets/app.js` + `assets/style.css`: shared template and UI labels (both languages) for any week.

Language: the choice is saved in localStorage (`xyla:lang`). With no saved choice, the browser language decides (zh* → 中文, otherwise English).
Checklist and quiz progress are stored by item **position**, so they're shared by both languages. **Keep the `en` and `zh` arrays in the same order and length.**

## Week file shape
```json
{
  "id": "week-05", "emoji": "🌱", "start": "2026-11-01", "end": "2026-11-14",
  "videos": { "YOUTUBE_ID": { "title": "...", "titleZh": "...", "channel": "...", "channelZh": "...", "length": "1:43", "short": false, "lang": "en" } },
  "en": { "title": "Week 5", "age": "...", "dates": "...", "bigThree": [ ... ], "...": "..." },
  "zh": { "title": "第5周", "age": "...", "dates": "...", "bigThree": [ ... ], "...": "..." }
}
```
Cards refer to videos by ID (`"videos": ["YOUTUBE_ID"]`), so both languages use the same videos. In 中文 mode, an English video shows the Chinese title plus a note that it's in English (`"lang": "en"`).

## Add a new week (both languages required)
1. Copy `weeks/week-03.json` → `weeks/week-05.json`. Set `id`, `emoji`, `start`/`end` (`YYYY-MM-DD`).
2. Write the **`en`** block and the **`zh`** block. They must have the same sections, the same number of items in each list, in the same order (checklist, todos, quiz, plays, scripts and their steps, timeline steps, details, watch, sources). Non-text fields (`icon`, `emoji`, `roots`, quiz `a`, `url`, `videos`, `timeline.now`, ruler numbers) should be identical in both.
3. Put videos in the top-level `videos` map with both `title`/`titleZh` and `channel`/`channelZh`.
4. Copy `week-03.html` → `week-05.html`, change `data-week="week-03"` to `data-week="week-05"`.
5. Add an entry to `weeks/weeks.json` with `id`, `file`, `emoji`, `start`, `end`, plus `en` and `zh` objects (`title`, `age`, `dates`, `tagline`). Commit and push. Pages updates in ~1 minute.
6. Check both languages on a phone-width screen (tap 中文 / English at the top).

Chinese style: write the zh block **from the meaning, not sentence by sentence**, the way an experienced mainland mom / 小红书育儿博主 would tell a friend. Short 口语 sentences, native word order, common parenting words (认生、大运动、精细动作、长牙、辅食、手指食物、独立入睡、陪玩、情绪安抚、修复关系、安全感). Avoid translationese (“当…的时候”chains, “进行…”, passive 被, overused “你的”, literal English metaphors). Facts and safety guidance must stay exactly the same as the English. Self-check every line: would a native speaker actually say it this way?

## Content fields (inside `en` / `zh`)
| Field | What it shows |
|---|---|
| `oneLiner`, `now` | headline line, "Xyla right now" chips |
| `bigThree` | 3 big tappable cards: `{icon, title, sub, roots, lines[], videos[]}` |
| `cards` | short topic cards (same shape) |
| `daily` / `todos` | daily checklist (resets each day) / one-time list |
| `quiz` | Do or Don't: `{q, a: "do"|"dont", why}` |
| `plays` | Lucky play pool: `{emoji, name, how, roots[], time}` |
| `scripts` | What to say: `{icon, when, steps:[{do, say}], note}` |
| `timeline` | `{now, hint, steps:[{label, note}], ruler:{label,min,max,from,to,age,ticks}, footer}` |
| `details` | "More detail" tucked-away cards |
| `watch` | pediatrician red flags |
| `sources` | `{label, url}` |

Roots (tag keys, always English in JSON; the page shows them translated): `Secure` 安全感, `Curious` 好奇, `Kind` 友善, `Brave` 勇敢, `Self-led` 自主, `Healthy` 健康.

Videos: only real YouTube IDs. Check with
`curl "https://www.youtube.com/oembed?url=https://www.youtube.com/watch?v=ID&format=json"` (200 = exists and embeddable).
Lite embeds: only a thumbnail loads until tapped.

Strings may contain simple HTML (`<b>`). Use curly quotes ’ “ ” inside text to avoid JSON escaping.

Preview locally: `python3 -m http.server` then open http://localhost:8000.

---
General info, not medical advice; ask your pediatrician. 一般信息，不是医疗建议；请咨询儿科医生。

## Big topics (one-page deep dives)
- Topic pages are stubs like `milk-at-one.html` with `<body data-topic="milk-at-one">`; content lives in `topics/<id>.json` (shared `videos`, `sources`, then `en` and `zh` with identical shape).
- List every topic in `topics/topics.json` (`id, file, emoji, weeks:[...], en:{title,tagline}, zh:{...}`). It shows on the home page under **Big topics / 重点话题**, and on any week listed in `weeks`.
- Topic sections: `bigThree`, `how` (rules), `schedule`, `tips`, `counter`, `quiz`, `watch`, `disagree`, `details`. State is saved per topic in localStorage (`xyla:<id>:oz:<date>`, `xyla:<id>:quiz`).
- **Guide pages** (`"kind": "guide"` in the topic JSON, e.g. `daycare-first-day`) use `buildGuide`: grouped checklists `pack` / `papers` (`items: [{id, text, note?, pre?}]`; `pre` = already done; ticks saved by id in `xyla:<id>:pack` / `:papers`), `plan` (countdown timeline), `about` (editable printable handout; edits in `xyla:<id>:about`; zh view can print the English version for teachers), `scripts` (goodbye, tap to reveal), `normal` + `talk`, `why` (cards with refs).
- **Privacy on the daycare page:** the repo is public. No daycare name, address, phones, teacher names, start date, hours, fees, door codes or account info — generic words only ("daycare", "teacher", "first day"). `scratch/daycare.py` asserts a list of banned strings before writing the JSON.

## Recipes / 菜谱
- Recipe content lives on the site. The list is `recipes.html`; each recipe has its own page, e.g. `recipes/beef-cheese-flatbread.html` (`<body data-recipe="…">`). A **Recipes / 菜谱** tab in the bottom bar (every page except the philosophy redirect) opens the list.
- All text is in `recipes/recipes.json` (`items`: `id`, `emoji`, `file`, plus `en` and `zh` with `title`, `tagline`, `intro`, and `sections`). A section may have `items` (bullets), `steps` (numbered), `text`, and optional `kind: "tips"`. The language toggle shows one language at a time, like the rest of the site. First name “Xyla” and age only — no other personal info.
- Add a new recipe: append an item to `recipes/recipes.json`, copy `recipes/beef-cheese-flatbread.html` to `recipes/<id>.html`, and change `data-recipe` to the new `id`. Then bump the cache version (include `recipes.html` and `recipes/*.html`).
- The home page also lists the same cards (linking to the on-site pages) above **Big topics**. Week page content is not changed. **Our family’s way** stays on the home page only.


## Cache-busting (important after every change to assets/ or data)
Phones cache `assets/app.js` and `style.css` (GitHub Pages sends `max-age=600`). An old cached script running against new data once broke the milk page. When you change `assets/` or any JSON, bump the version on **every** page stub:
`V=$(date +%Y%m%d%H%M); sed -i -E "s#(assets/(style\.css|app\.js))(\?v=[^\"]*)?\"#\1?v=$V\"#g" *.html recipes/*.html`
`app.js` reads its own `?v=` and adds it to every data fetch. Each section renders inside `safe()`, so one bad section can't blank the whole page, and saved data is shape-checked before use.

## Video rule (Melody's standing rule)
"Not everything requires a video. Only things I need to understand how to do get a video. Things like 'why' just get a text reference, unless it's super important and from a very high-reputation source."
- **Embed** (`videos`) only for hands-on how-to skills: stairs feet-first, helping her stand, push-walker use, slide safety, safe-sleep setup, choking prevention, cup/straw-cup training, formula→milk mixing, bottle weaning.
- **Text reference** (`refs: [{label, url}]` on a card, shown as "📎 Learn more / 延伸阅读") for why/concept material: explainers, Q&As, talks.
- At most **one** top-tier concept video per page, only if it's central (currently Harvard Center's "5 Steps for Brain-Building Serve and Return").
- Every embedded video must pass the oEmbed check and come from a reputable channel.

## Weekly rules (added Oct 2026)
- **One bilingual site** (this repo). A separate Chinese site was tried and dropped; `xyla-weekly-zh` now only redirects here with `?lang=zh`. `?lang=en|zh` in any URL sets (and saves) the language.
- **Each language in its own voice.** English for Melody; Chinese natural and warm, readable by the grandparents. Not line-by-line translation. Facts and safety must match.
- When the two languages’ lists differ in length/content, set `"perLang": true` at the top of the week JSON: checklist/quiz progress is then saved per language (`xyla:<id>:<lang>:…`). Weeks 1 and 3 still use shared, same-order lists.
- **One week per page, Monday–Sunday:** Week 3 = Oct 4–11, Week 4 = Mon Oct 12 – Sun Oct 18, 2026, **Week 5 starts Mon Oct 19**, Week 6 Oct 26, and so on. Never write “these two weeks / 这两周”.
- Order: where she is now (body, brain, feelings, understanding, where it’s heading) → do & don’t with why → what’s next in detail → plays. Secure-first, six roots.
- **Big 3 must be actionable this week:** each with When / How / Say (exact words). Descriptions go in the “Where she is now” cards.
- **Feelings:** describe her real current phase from Melody’s updates and what the next cycle brings; don’t default to “stranger anxiety.”
- **Plays carry over:** review all earlier weeks’ plays; keep those that still fit (mark “(Wk N)” / “(Wk N, harder)”), drop outgrown ones (Ditty Bird, give-and-take, leave-and-come-back peekaboo…) unless there’s a harder version.
- **Plays have stable ids + “Mastered / 会了”:** every play needs an `id` (kebab-case, same in `en` and `zh`, and **kept identical when a play is carried over** to later weeks; a harder version keeps the same id unless it’s really a new game). Tapping “✓ Mastered” saves it on that phone in `xyla:mastered` and hides it from the list and the lucky pick in every week; mastered ones collapse into “Mastered (n)” with Undo, plus a “📋 Copy mastered list” button. The site is static, so Melody pastes that list to the assistant; when planning the next week, **drop those ids from the carry-over for everyone**. Week 4 ids: couch-to-mama, hands-busy-standing, stand-to-stand-gap, squat-pick-up, one-hand-walk, push-walker-delivery, stairs-down, playground-mission, bring-it, throw-basket, point-name-walk, pen-book-turns, echo-and-add, family-photo-book, quiet-board-book, this-or-that, cup-shuffle, stack-crash, lid-lab, freeze-dance, rhythm-copy, gesture-songs, copy-me, wipe-up-helper, solo-play-checkins, peer-time, daytime-night-night, messy-tray, water-table.
- **Family sync (Google Apps Script):** `SYNC_URL` at the top of `assets/app.js` holds the web app’s `/exec` URL; empty = off. Requests are `fetch(SYNC_URL, {method:'POST', mode:'no-cors', headers:{'Content-Type':'text/plain'}, body: JSON})` and fail silently.
  - Mastered toggle posts `{action:'mastered'|'unmastered', play_id, play_name, week, device}`.
  - **📝 Notes / 记一笔** (top of every `week-*` page) posts `{action:'note', week, page, author, note}`; shows “Saved ✓ / 已记下 ✓” and keeps a local list (`xyla:notes`, last 100; 📱 = saved on the phone only, not sent). While `SYNC_URL` is empty, notes are saved locally only.
  - `device`/`author` = who’s using the phone, picked once in the notes panel and saved in `xyla:device`: `Mama`, `Grandma`, `Grandpa`, `Other` (shown as 妈妈 / 奶奶/外婆 / 爷爷/外公 / 其他). Mastered posts send `unset` until one is picked.
  - Live endpoint is set. Data lands in Google Sheet `1g9G32eL95Jt-fd7Ggv2kSJgUWpgo3s7Xi7uZSTMXC54`, tabs `notes` and `mastered`. **When planning each week, read both tabs first** (user-Google-sheets connector): use the notes for “where she is now”, and drop mastered play ids from the carry-over.
- **🤟 Baby signs (recurring, every week):** each week JSON carries a `signs` block in both languages (`title, nav, hint, trackLabel, stages, intro, items:[{id, emoji, name, sub, lines, videos}], cards`). Copy it forward every week and update it from Melody’s news. The tracker (Seen/Tried/Uses) is saved per sign id in `xyla:sign:<id>`, so it carries across weeks — keep ids stable (`eat`, `all-done`, …). Started Week 4 with EAT + ALL DONE (ASL). Add new signs slowly, one or two at a time (e.g. `more`, `milk`, `help`), only once the earlier ones are sticking (she tries or uses them). **Signs use still images, not videos:** each item has `images: [{src, alt, caption, credit?}]` with a start → end pair or arrows showing the motion, saved in `assets/signs/` (small SVG/PNG/WebP; `src` must start with `assets/signs/` or the code ignores it). Only images we may republish: our own simple SVG drawings (current ones: `eat.svg`, `all-done.svg`, drawn for this site) or freely licensed images such as Wikimedia Commons, credited as the license requires in `credit`. Never hotlink or copy images from sign-language sites. Alt text and captions in both languages; both languages use the same image files. Keep a 🤟 daily-checklist item. Everyone signs the same way (also in the family principles summary).
- **Our family’s way / 家庭教养原则** (`family-principles.html`, `weeks/family-principles.json`, week-style page with `perLang` and per-page section titles via `labels`; listed first in `topics/topics.json`). Shared family principles, not a lecture to grandparents: anchored on “没有调皮的孩子，只有没被看懂的成长需求” and play schemas (Athey, Bruce, Nutbrown). Sections: 3-second check (big3), 7 principles (cards; incl. “don’t interrupt her focus” — Montessori deep concentration), “we all agree” summary (daily), Not this → Try this (scripts), schema guide (details). Respectful “our family’s way” tone, no videos. It lives on the home page under **Big topics / 重点话题**. Do not attach it to weekly pages (keep `weeks` empty in `topics/topics.json`) — Melody asked to leave it on the main page only. `philosophy.html` now just redirects there.
- `labels` in a week JSON language block overrides section titles/hints and nav labels for that page (`big3`, `topics`, `today`, `scripts`, `more`, `*Hint`, `nav`).

- **Weeks 5–6 were skipped** (no pages; Melody’s updates resumed Nov 2026). Week 7 = Nov 2–8, Week 8 = Nov 9–15. Week 7/8 generator: `scratch/week07_08.py`. Signs now: `eat`, `all-done`, `milk` (added Wk 7, `assets/signs/milk.svg`, our own drawing). New play ids Wk 7: floor-to-stand, squat-to-stand (replaces squat-pick-up), point-honor, door-open-close, faucet-pour, in-and-out, cup-sips, swim-bath-pour, mouth-ok-basket, mirror-signs; Wk 8 adds bye-bye-teddy, hat-on-off. Dropped after Wk 4: hands-busy-standing, stairs-down, push-walker-delivery, squat-pick-up (Wk 8 also drops stand-to-stand-gap, throw-basket, messy-tray).
- **Play sourcing (Melody, Nov 4):** draw play ideas mainly from what parents actually do on Xiaohongshu / Instagram (#montessoritoddler, 早教 1岁), with research only as a safety/age check. Adapt for mouthing (toilet-paper-tube rule). Wk 7–8 added color-match-1/-2, posting-box, tube-ball-drop, big-sticker, sticky-wall, pipe-colander; generator patch in `scratch/week07_08_social.py`.
- **Week 9 = Nov 16–22** (generator `scratch/week09.py`, built from week-08.json). Sheet tabs were empty when planned (no mastered ids, no notes). New sign: `more` (`assets/signs/more.svg`, our own drawing); OPEN/HELP are spoken only until MORE sticks. Nov 15: milk transition and daycare adjustment are done, so Week 9 has no milk-amount, Milk-at-one or daycare-adjustment content (see `trim()`). Standing is not a focus this week (she’s figuring floor-to-stand out herself; see `refocus()`): no “Up from the floor” big thing, and floor-to-stand / squat-to-stand / stool-stand-steps plays are dropped. The week is rebuilt around her strength as an observer who learns by watching; Big 3 are points→words, “Show me, then her turn,” and first open cup, plus the reading card and signs. New “What she’s ready to try at 12 months” card (CDC 1-year + 15-month refs only). Soft blocks instead of small blocks. New play ids: bubbles-more, ready-set-go, open-help-jar, show-me-basket, stack-cups, tower-steps, trade-and-back, first-scribble, shape-sorter-circle, sock-helper, nature-basket, book-pick, watch-try-tools, knob-puzzle, light-switch. Dropped: bye-bye-teddy, daytime-night-night, peer-time, door-open-close, color-match-1, plus the three standing plays above. “Our family’s way” stays on the home page only.
- **Week 11 = Nov 30 – Dec 6** (generator `scratch/week11.py`, built from week-09.json; no Week 10 page, made on Nov 26). Sheet: mastered `one-hand-walk` (dropped); notes empty. Melody’s Nov 26 direction: at 1–3 the basics matter most (back-and-forth turns, reading together, free play, comfort, curiosity); no drilling words, colors, letters. Speech practice paused in favor of body language. Big 3: back-and-forth turns (with a Daddy part), read together every day, harder movement play. `color-match-2` dropped (no color drilling). No new sign (still EAT, ALL DONE, MILK, MORE; HELP next once MORE sticks). No videos this week (old Wk 9 clips dropped; the cup clip was infant-labeled). New play ids: bumpy-walk, carry-walk, basket-push, floor-beam, cushion-mountain, squat-and-drop, big-ball-kick, step-on-off, dad-floor-time, bath-talk. Xiaohongshu mentions removed from carried play text; “Melody” replaced with “Mama” in the signs card.
- **Week 12 = Dec 7 – 13** (generator `scratch/week12.py`, built from week-11.json; **English only**, `data-site-lang="en"`, no `zh` block in the week JSON or its weeks.json entry). Sheet: mastered only `one-hand-walk` (already dropped); notes empty. Big 3: walking outside (hand → one finger → a few steps to Mama; carrying a small bag), naming things in everyday moments (two-choice “Where is the ball?”, talking-pen “another one?”), little jobs (door routine; kitchen counter via a learning tower labeled 12 months+ / hip / low table — never a regular chair). New sign: `help` (`assets/signs/help.svg`, our own drawing). Week 11 “Mama + Daddy” talk section becomes “👨 For Daddy” (video calls, time at home). One gentle new-sibling card (“baby brother” only; no name, date, or birth details on the public page). Dropped: `couch-to-mama` (outgrown). New play ids: finger-to-free, my-own-bag, where-is-it, door-knock-job, counter-helper, two-of-the-same, daddy-video-show, brother-helper. `research-12-24` topic also listed on week-12. No videos.
