# Week 11 (Nov 30 – Dec 6, 2026) generator. Built from week-09.json (plays + signs carried over).
# Focus (Melody, Nov 26): basics matter most at 1–3 — back-and-forth turns, daily reading, free play,
# soothing, curiosity. No drilling words/colors/letters. Speech practice paused; body expression focus.
# Big 3: serve-and-return turns (with a Daddy part), daily reading together, movement challenge.
# No videos this week (no verified 12m+ how-to clip needed; old week-9 clips dropped: one was infant-labeled).
import json, copy
W9 = json.load(open("weeks/week-09.json"))
PL = {L: {p["id"]: p for p in W9[L]["plays"]} for L in ("en", "zh")}

def P(i, emoji, en, zh, roots, t):
    return {"en": {"id": i, "emoji": emoji, "name": en[0], "how": en[1], "roots": roots, "time": t[0]},
            "zh": {"id": i, "emoji": emoji, "name": zh[0], "how": zh[1], "roots": roots, "time": t[1]}}

# ---- carried plays: (id, None = keep text | (en_how, zh_how) override) ----
DROP = {"one-hand-walk",   # mastered (sheet, Nov 16)
        "color-match-2",   # no color drilling
        }
CARRY = [
 ("couch-to-mama", ("Now that she takes steps: couch to you, then <b>one step farther each day</b>. Kneel with open arms; let her wobble and fall into you. (Wk 4, harder)",
                    "她已经能迈几步了：从沙发走到您怀里，<b>每天往后退一小步</b>。您蹲着张开手，让她晃一晃、扑过来。（第4周，升级）")),
 ("playground-mission", ("Slides and stairs are easy for her now. Try the <b>low climbing parts</b>: a small ramp, a low step-up, a short wobbly bridge holding your finger. You stay right next to her. (Wk 1, harder)",
                         "滑梯、楼梯她已经很熟了。试试<b>矮的攀爬区</b>：小坡道、矮台阶、短短的晃晃桥，牵着您一根手指。您就在旁边。（第1周，升级）")),
 ("bring-it", ("Walking delivery: “Can you bring the ball to Daddy?” Point to Daddy. She carries it over herself. (Wk 1, harder)",
               "走着送东西：“把球拿给爸爸好不好？”手指一下爸爸，让她自己拿着走过去。（第4周，升级）")),
 ("point-name-walk", ("On a walk, follow <b>her</b> points. She points at a dog → look, say it, pause: “Dog! The dog is sleeping.” Wait for her next point. (Wk 3)",
                      "出门散步，跟着<b>她</b>指的走。她指狗狗 → 您看过去、说出来、停一停：“狗狗！狗狗在睡觉。”等她再指下一个。（第4周）")),
 ("pen-book-turns", None),
 ("echo-and-add", ("Copy <b>her</b> first: her sound, her clap, her face. Then add one small thing and wait. She claps → you clap and say “Yay!” → pause. No “say ___.” (Wk 3)",
                   "先学<b>她</b>：她发什么音、怎么拍手、做什么表情，您照着来一遍，再加一点点，然后等她。她拍手 → 您也拍、说“耶！”→ 停一停。别让她“说××”。（第3周）")),
 ("family-photo-book", None),
 ("quiet-board-book", ("She turns the pages. You <b>talk about the pictures</b> instead of reading every word: “Look, the bear is sleeping.” Pause 5 seconds for her point or sound. Stop when she wanders off. (Wk 1)",
                       "她自己翻，您<b>聊图</b>，不用一个字一个字念：“看，小熊睡着了。”停5秒等她指一指或出个声。她走开就结束。（第1周）")),
 ("this-or-that", None),
 ("cup-shuffle", None),
 ("stack-crash", None),
 ("lid-lab", None),
 ("freeze-dance", None),
 ("rhythm-copy", None),
 ("gesture-songs", None),
 ("copy-me", None),
 ("wipe-up-helper", None),
 ("solo-play-checkins", None),
 ("water-table", None),
 ("point-honor", None),
 ("faucet-pour", None),
 ("in-and-out", None),
 ("cup-sips", None),
 ("swim-bath-pour", None),
 ("mouth-ok-basket", None),
 ("mirror-signs", ("In front of a mirror: EAT, MILK, ALL DONE, MORE. Slowly, saying each word. Copy whatever she does back. (Wk 7)",
                   "对着镜子比：吃、奶、吃完了、还要。慢慢比，边比边说。她做什么，您就学她做一遍。（第7周）")),
 ("hat-on-off", None),
 ("posting-box", None),
 ("tube-ball-drop", None),
 ("big-sticker", None),
 ("sticky-wall", None),
 ("pipe-colander", None),
 ("bubbles-more", None),
 ("ready-set-go", None),
 ("open-help-jar", None),
 ("show-me-basket", None),
 ("stack-cups", None),
 ("tower-steps", None),
 ("trade-and-back", None),
 ("first-scribble", None),
 ("shape-sorter-circle", None),
 ("sock-helper", None),
 ("nature-basket", None),
 ("book-pick", None),
 ("watch-try-tools", None),
 ("knob-puzzle", None),
 ("light-switch", None),
]
ALL9 = [p["id"] for p in W9["en"]["plays"]]
assert set(ALL9) - DROP == {c[0] for c in CARRY}, set(ALL9) - DROP ^ {c[0] for c in CARRY}

NEW = [
 P("bumpy-walk", "🌿", ("Bumpy-ground walk", "Hold one finger and walk on <b>grass, sand, a gentle slope up and down</b>, or playground wood chips. Shoes on outside; let her pick the path. Wood chips and pebbles go in mouths, so watch closely. Rainy day: a hallway of couch cushions and a folded blanket."),
   ("坑坑洼洼走一走", "牵一根手指，在<b>草地、沙地、小坡（上坡下坡都走）</b>或游乐场的木屑地上走。户外穿鞋；路线让她挑。木屑、小石子容易进嘴，要盯紧。下雨天：在走廊铺沙发垫和叠起来的毯子走。"), ["Brave", "Healthy"], ("10 min", "10分钟")),
 P("carry-walk", "🧸", ("Carry it over", "Hand her something to carry while she walks: a teddy, a small ball, a cushion, a light bag. Full hands make balance harder, in a good way. “Can you take Teddy to bed?”"),
   ("拿着东西走", "让她手里拿着东西走：小熊、小球、靠垫、轻轻的小包。手里有东西，平衡就更难，正好练。“把小熊送去睡觉好不好？”"), ["Healthy", "Self-led"], ("5 min", "5分钟")),
 P("basket-push", "🧺", ("Laundry-basket push", "Put 3–4 books in a laundry basket so it doesn’t tip or slide away. She pushes it across the room (rugs and carpet are harder, so better). Unload together at the other end."),
   ("推洗衣篮", "洗衣篮里放三四本书压一压，不容易翻、也不会滑太快。让她推着走一屋子（在地毯上推更费劲，更好）。推到头一起把书拿出来。"), ["Healthy", "Self-led"], ("5 min", "5分钟")),
 P("floor-beam", "🪵", ("Board walk", "A 2×4 board or a strip of painter’s tape <b>flat on the floor</b>, never raised. She walks along it holding your finger; later, just your fingertip. Stepping off is fine. Outside, a low curb works the same way."),
   ("走“独木桥”", "一根木板（2×4 那种）或一条美纹纸胶带，<b>平放在地上</b>，不要垫高。牵着您一根手指沿着走，熟了只搭一个指尖。踩出去也没关系。户外的矮马路牙子也一样。"), ["Brave", "Healthy"], ("5 min", "5分钟")),
 P("cushion-mountain", "⛰️", ("Cushion mountain", "Pile couch cushions and pillows on the floor for her to climb over. On the couch: teach <b>down feet first</b> — turn her onto her tummy and slide her legs down. Say “Turn around, feet first” every time."),
   ("靠垫小山", "把沙发垫、枕头堆在地上让她爬过去。爬沙发时教她<b>脚先下</b>：帮她转过身、趴着，腿先往下滑。每次都说：“转过来，脚先下。”"), ["Brave", "Healthy"], ("10 min", "10分钟")),
 P("squat-and-drop", "🏀", ("Squat and drop", "While she’s standing, scatter a few balls on the floor and put a basket <b>up on the couch</b>. She squats, picks one up, stands, and drops it in. Cheer when it lands."),
   ("蹲下捡、站起来放", "她站着的时候，地上撒几个球，篮子放在<b>沙发上</b>。她蹲下捡一个、站起来、扔进篮子。进了就一起欢呼。"), ["Healthy", "Curious"], ("5 min", "5分钟")),
 P("big-ball-kick", "⚽", ("Big-ball kick", "A big, soft, light ball. You kick it gently toward a wall; she walks into it or tries a kick holding your finger. Most kids kick properly around 18 months, so walking into it counts."),
   ("踢大球", "用一个又大又软又轻的球。您先轻轻往墙上踢；她走过去撞到球、或牵着您手指试着踢一下，都算。大多数宝宝18个月左右才真正会踢，现在撞一撞就很好。"), ["Healthy", "Brave"], ("5 min", "5分钟")),
 P("step-on-off", "🪜", ("Step up, step down", "A low, sturdy step: a curb, the bottom stair, a thick firm book. She steps up and down holding your finger, then tries with no hand. Stand on the side she might fall toward."),
   ("上一步，下一步", "找一个矮矮的、稳的台阶：马路牙子、楼梯最下面一级、一本又厚又硬的书。牵着您手指上去、下来，熟了试试不牵手。您站在她可能摔的那一侧。"), ["Brave", "Healthy"], ("5 min", "5分钟")),
 P("dad-floor-time", "👨", ("Daddy’s floor time", "10 minutes, phone in another room. Daddy lies on the floor and <b>follows her</b>: whatever she picks up, he looks, names it, and waits. No teaching. If she climbs on him, he’s a mountain."),
   ("爸爸趴地上陪玩", "每天10分钟，手机放到别的屋。爸爸趴在地上<b>跟着她玩</b>：她拿什么，爸爸就看什么、说什么，然后等她。不用教。她爬到爸爸身上，爸爸就当一座小山。"), ["Secure", "Kind"], ("10 min", "10分钟")),
 P("bath-talk", "🛁", ("Bath and dressing chat", "Say what’s happening as you go, then pause: “Foot in… (wait) …other foot!” She already lifts her legs, so when she does, answer it: “You lifted your foot! Thank you.” Talking, not quizzing."),
   ("洗澡穿衣聊一聊", "边做边说，说完停一停：“脚脚进去……（等一等）……另一只！”她已经会抬腿了，抬的时候就接上：“你自己抬脚啦！谢谢宝贝。”是聊天，不是考她。"), ["Kind", "Secure"], ("daily", "每天")),
]

def plays(L):
    out = []
    for pid, ov in CARRY:
        p = copy.deepcopy(PL[L][pid])
        if ov: p["how"] = ov[0 if L == "en" else 1]
        for a, b in (("（Instagram、小红书都有人做）", "（很多家长都这么玩）"), ("（小红书很火的贴纸游戏）", "（家长们很爱玩的贴纸游戏）"), ("（Instagram、小红书DIY）", "（家长自己动手做）")):
            p["how"] = p["how"].replace(a, b)
        out.append(p)
    return [n[L] for n in NEW] + out

def signs(L):
    s = copy.deepcopy(W9[L]["signs"])
    if L == "en":
        s["intro"] = ("Same four signs: <b>EAT</b>, <b>ALL DONE</b>, <b>MILK</b>, <b>MORE</b>. No new sign this week. She’s talking with her body right now (pointing, clapping, copying), so signs fit her well. "
                      "Use them in real moments, say the word each time, and answer any rough try as if she said it. Once she uses MORE on her own, <b>HELP</b> is next.")
    else:
        s["intro"] = ("还是这四个：<b>吃</b>、<b>吃完了</b>、<b>奶</b>、<b>还要</b>。这周不加新的。她现在主要用身体“说话”（指、拍手、学动作），手语正合适。"
                      "在真实的时候用，每次嘴里说出来；她比得歪歪扭扭也当她说了，马上回应。等她自己会比“还要”了，下一个加<b>“帮忙”</b>。")
    s = json.loads(json.dumps(s, ensure_ascii=False).replace("Melody, Dad", "Mama, Daddy"))
    return s

def R(label, url): return {"label": label, "url": url}
DOI = lambda d: "https://doi.org/" + d

EN = {
 "title": "Week 11", "age": "13 months", "dates": "Nov 30 – Dec 6, 2026",
 "now": [
  "🚶 Stands alone and takes a few steps on her own",
  "🧗 Confident on stairs, slides, and baby playground equipment",
  "👉 Points to ask and to show you things",
  "👏 Claps, waves, and copies what you do",
  "🦵 Lifts her legs and arms to help with dressing",
  "🤫 Not interested in talking right now · talks with her body instead",
  "👀 Watches closely, then figures out how things work",
  "🏊 Swims since June",
  "✋ “Mine!” Won’t give things up without agreeing",
  "🍽️ Eats family food in bigger pieces",
  "🦷 Still mouths things",
 ],
 "oneLiner": "Thirteen months: a new walker who talks with her body and learns by watching. This week is about the basics that matter most: <b>back-and-forth turns</b> (follow her, answer, then pause), <b>reading together every day</b>, and <b>harder movement play</b>. No drilling words, colors, or letters.",
 "bigThree": [
  {"icon": "🎾", "title": "Back-and-forth turns", "sub": "Everyone · all day · Daddy too", "roots": ["Secure", "Curious", "Kind"],
   "lines": [
    "<b>What it is:</b> like a game of catch. She “serves” with a point, a sound, a look, or by handing you something. You “return” it: look where she looks, say something short, smile. Then <b>wait for her next move</b>. Each round counts, even with no words.",
    "<b>When:</b> anytime she’s awake and you’re together. Easy moments: meals, bath, getting dressed, walks, the floor after daycare.",
    "<b>How:</b> ① <b>Follow her lead</b>: notice what she’s looking at or holding. ② <b>Answer it</b>: name it, copy her, or help. ③ <b>Pause and count to five</b> in your head. Most of us skip the pause. ④ When she answers (a look, a point, a sound), go again.",
    "<b>Say:</b> she points at a bird → “Bird! 小鸟.” (pause, count to five) She looks at you → “It flew away!” She hands you a block → “Thank you! One block.” Hand it back and wait.",
    "<b>Not this:</b> talking nonstop like a narrator with no gaps, quizzing (“What color is this? Say ball!”), or scrolling a phone while she tries to get your attention.",
    "<b>For Daddy:</b> speak whatever language comes naturally. Start with three moments a day: bath or dressing (“foot, 脚脚”), one walk where she leads and you answer her points, and one book at bedtime. 10 minutes of floor time with the phone in another room is a great start.",
   ],
   "refs": [R("Harvard Center on the Developing Child: Serve and return", "https://developingchild.harvard.edu/science/key-concepts/serve-and-return/"),
            R("Gilkerson et al. 2018, Pediatrics: back-and-forth talk at 18–24 months and language/IQ years later", DOI("10.1542/peds.2017-4276"))]},
  {"icon": "📚", "title": "Read together every day", "sub": "Short is fine · 2–3 times a day", "roots": ["Curious", "Secure"],
   "lines": [
    "<b>When:</b> a few short times a day (2–5 minutes each), plus 1–2 calm books at bedtime. Daddy takes the bedtime book.",
    "<b>How:</b> she sits on your lap or next to you. <b>She turns the pages</b>, even if she skips. You <b>talk about the pictures</b> instead of reading every word. She points → you name it, add a little, pause.",
    "<b>Say:</b> “Look, the bear is sleeping. Shh.” (pause) She points at the duck → “Duck! The duck is swimming, like you!”",
    "<b>Books that work now:</b> sturdy board books, lift-the-flap, real-photo books, simple rhymes, a family photo album. A low basket of 3–5 books she can reach, swapped weekly.",
    "<b>Let it go:</b> if she wanders off, the book is done. Chewing, flipping back and forth, and the same book ten times are all normal.",
   ],
   "refs": [R("AAP 2014: reading together from infancy (policy)", DOI("10.1542/peds.2014-1384")), R("Reach Out and Read", "https://www.reachoutandread.org/")]},
  {"icon": "🧗", "title": "Harder movement play", "sub": "Body · a few times a day", "roots": ["Brave", "Healthy", "Self-led"],
   "lines": [
    "<b>Why:</b> stairs and slides are easy for her now. New walkers get steadier by trying things a little hard for them.",
    "<b>Try this week:</b> walk on <b>grass, sand, slopes up and down</b> · <b>carry something</b> while walking · <b>push a laundry basket</b> with a few books inside · walk along a <b>2×4 flat on the floor</b>, holding your finger · climb over <b>couch cushions</b> · <b>squat</b> to pick up a ball and drop it in a basket on the couch · walk into or kick a <b>big soft ball</b> · <b>step on and off</b> a low step or curb.",
    "<b>How:</b> pick one or two a day. Stay close enough to catch, but <b>let her wobble</b> and sit down on soft ground. Small falls are how balance gets better. Help only when she’s stuck or about to get hurt.",
    "<b>Couch rule:</b> getting down, always <b>feet first</b>: turn onto her tummy, legs slide down. Say “Turn around, feet first” every time.",
    "<b>Say:</b> “Up the hill… down the hill!” “You did it yourself!” After a tumble, if she’s OK: “Bump! You sat down. Up again?” (calm voice, no gasp).",
    "<b>Keep safe:</b> beams stay flat on the floor; climbing only on low things; stair gates at the top; furniture anchored; watch wood chips and pebbles, since she still mouths things.",
   ],
   "refs": [R("Rady Children’s: developmental activities 12–18 months (PDF)", "https://www.rchsd.org/documents/2025/01/developmental-activities-12-18-months.pdf/"),
            R("Brussoni et al. 2015: risky outdoor play review", DOI("10.3390/ijerph120606423"))]},
 ],
 "cards": [
  {"icon": "🦵", "title": "Where she is now: body", "sub": "A brave new walker", "roots": ["Brave", "Healthy"], "lines": [
    "She <b>stands alone and takes a few steps</b> on her own, climbs stairs, and loves slides. That’s right on time for 13 months.",
    "New walkers walk with feet wide and arms up, and fall a lot. Over the next weeks her arms come down and her steps get longer.",
    "<b>Heading toward:</b> walking more than crawling, carrying toys while walking, squatting to play, climbing on and off the couch (usually by 15–18 months)."]},
  {"icon": "🙌", "title": "Where she is now: talking with her body", "sub": "Points, claps, copies", "roots": ["Curious", "Kind"], "lines": [
    "Right now she isn’t interested in talking, and that’s OK. She <b>points</b>, <b>claps</b>, <b>copies</b> what you do, and lifts her legs to help you dress her. All of that is communication.",
    "We’re pausing speech practice and following her body language instead. Answer every point and gesture as if she said a sentence.",
    "Understanding comes before talking. Watch for her looking at things you name or following “give me” with your hand out."]},
  {"icon": "💛", "title": "Where she is now: feelings and self", "sub": "“Mine!” and proud", "roots": ["Secure", "Self-led"], "lines": [
    "She knows what she wants and holds on to it (“Mine!”). That’s a healthy sense of self, not bad behavior. Ask or trade before taking things.",
    "She loves doing it herself after watching you. Give her time before you step in.",
    "When she’s upset: get close, name it in a few words (“You’re mad. You wanted it.”), hold her if she wants. Calming down with you is how she learns to calm down alone later."]},
  {"icon": "🧭", "title": "What matters most at 1–3", "sub": "And what doesn’t", "roots": ["Secure", "Curious"], "lines": [
    "<b>Matters a lot:</b> warm back-and-forth with the people who love her, reading together, free play, comfort when she’s upset, and room to explore. These are linked with language, self-control, and confidence years later.",
    "<b>Matters very little long term:</b> how early she talks, naming colors, knowing toy names, letters, or characters. Kids who learn these later catch up, and early head starts on these tend to fade within a few years.",
    "<b>The one reason to watch milestones:</b> to catch a real problem early (like hearing). That’s a check, not a race. See “When to call the doctor.”"],
   "refs": [R("Bailey et al. 2017: why early skill boosts often fade", DOI("10.1080/19345747.2016.1232459"))]},
  {"icon": "📵", "title": "Phones down around her", "sub": "Protects the back-and-forth", "roots": ["Secure", "Kind"], "lines": [
    "No screens for her at this age, other than video calls with family.",
    "The bigger one is <b>our</b> phones: a large study of 12–36-month-olds found more screen time at home went with fewer words and fewer back-and-forth turns between parent and child.",
    "Easy fix: a phone basket during meals, bath, and floor time. If you must check it, tell her: “Mama’s checking one thing,” then put it away."],
   "refs": [R("Brushe et al. 2024, JAMA Pediatrics: screen time and parent–child talk", DOI("10.1001/jamapediatrics.2023.6790"))]},
  {"icon": "🗺️", "title": "Where the stage is heading", "sub": "Next few months", "roots": ["Curious", "Self-led"], "lines": [
    "By about 15 months, many toddlers: walk a few steps alone, point to ask for things, follow “give me” with a gesture, stack two things, copy other children, and try one or two words (either language counts).",
    "Pretend play starts soon: feeding a doll, talking on a toy phone. A toy spoon and a doll are good to have around.",
    "Bring questions to the 15-month checkup."],
   "refs": [R("CDC: milestones by 15 months", "https://www.cdc.gov/act-early/milestones/15-months.html")]},
 ],
 "daily": [
  "🎾 10+ back-and-forth rounds: follow her, answer, count to five",
  "👨 Daddy: bath or dressing chat + one book at bedtime",
  "📚 2–3 short book times; she turns the pages",
  "🧗 One or two harder movement plays (bumpy ground, basket push, cushions, step up/down)",
  "📵 Phones in the basket at meals, bath, and floor time",
  "🤟 EAT, MILK, ALL DONE, MORE, saying the word each time",
  "🤝 Ask or trade before taking something from her hand",
  "Brush teeth twice (rice-grain smear)",
 ],
 "todos": [
  "Show Daddy the Big 3 (or send him this page)",
  "Book basket: 3–5 board books, low, where she plays; swap some out",
  "Find a 2×4 board or painter’s tape for the floor “beam”",
  "Pick a laundry basket for pushing; add a few books so it doesn’t tip",
  "Get a big soft ball (bigger than her head, light)",
  "Find a nearby park with grass, a gentle slope, or sand",
  "Set up a phone basket by the dining table",
 ],
 "quiz": [
  {"q": "She points at a bird. You say “Bird!” and then wait a few seconds, looking at her.", "a": "do", "why": "That pause is her turn. A look, a point, or a sound back counts as her answer."},
  {"q": "You hold up a toy and ask “What color is this? Say red!”", "a": "dont", "why": "Quizzing ends the conversation. Just enjoy it together: “A red truck! Vroom.” Colors come on their own later."},
  {"q": "Daddy talks to her in his own language, even if it’s different from Mama’s.", "a": "do", "why": "Each person speaking their most natural language is the best input. Two languages don’t confuse her."},
  {"q": "She wobbles on the grass and sits down hard but isn’t hurt. You quickly pick her up and carry her.", "a": "dont", "why": "Stay calm and let her get up herself: “Bump! Up again?” Small falls on soft ground teach balance."},
  {"q": "She gets off the couch by turning onto her tummy and sliding down feet first.", "a": "do", "why": "That’s the safe way. Say “feet first” every time so it becomes a habit."},
  {"q": "During reading, she keeps flipping pages before you finish the words.", "a": "do", "why": "Let her lead. Talk about whatever page she stops on. Short and fun beats finishing the book."},
  {"q": "You narrate everything nonstop so she hears as many words as possible.", "a": "dont", "why": "Words alone matter less than back-and-forth turns. Talk, then leave gaps for her to answer."},
 ],
 "scripts": [
  {"icon": "🎾", "when": "She points or hands you something", "steps": [
    {"do": "Look where she’s looking.", "say": "Oh! You see the dog."},
    {"do": "Add a little, then count to five.", "say": "The dog is sleeping. 狗狗在睡觉. (wait)"},
    {"do": "Answer whatever she does next.", "say": "You’re clapping! Yes, a happy dog."}],
   "note": "No words needed from her. A look, a point, a sound, or a smile is her turn."},
  {"icon": "👨", "when": "Daddy isn’t sure what to say", "steps": [
    {"do": "Say what you’re doing.", "say": "Daddy’s making coffee. Hot, hot."},
    {"do": "Say what she’s doing.", "say": "You’re pushing the basket. Push, push!"},
    {"do": "Copy her, then wait.", "say": "(She claps) Clap clap! (wait)"}],
   "note": "Short and simple is best. Any language is fine. Then pause."},
  {"icon": "🤕", "when": "She wobbles and falls on soft ground", "steps": [
    {"do": "Stay calm. Check her face first.", "say": "Bump! You sat down."},
    {"do": "If she’s fine, invite her back.", "say": "Up again? I’m right here."},
    {"do": "If she cries, comfort first.", "say": "That surprised you. I’ve got you."}],
   "note": "Your calm face tells her she’s safe to keep trying."},
  {"icon": "🛋️", "when": "She wants to get off the couch or bed", "steps": [
    {"do": "Turn her gently onto her tummy.", "say": "Turn around…"},
    {"do": "Let her legs slide down.", "say": "Feet first!"},
    {"do": "Celebrate.", "say": "You got down by yourself!"}],
   "note": "Same words every time. Soon she’ll turn around on her own."},
 ],
 "details": [
  {"icon": "🧠", "title": "Why the back-and-forth matters more than word count", "sub": "What the studies found", "roots": ["Curious"], "lines": [
    "A study of 4–6-year-olds found that the number of <b>back-and-forth turns</b> at home, more than the number of words they heard, was linked with stronger activity in the brain’s language area.",
    "Another study recorded families at 18–24 months: more conversational turns then went with better language and thinking scores at 9–14 years.",
    "Both are <b>correlations</b>, not proof, and both are single studies. But they fit with many others: responsive, warm talk is one of the most consistent findings in child development."],
   "refs": [R("Romeo et al. 2018, Psychological Science", DOI("10.1177/0956797617742725")), R("Gilkerson et al. 2018, Pediatrics", DOI("10.1542/peds.2017-4276"))]},
  {"icon": "🤸", "title": "Why let her wobble", "sub": "Small risks, big gains", "roots": ["Brave", "Healthy"], "lines": [
    "Balance improves by practicing right at the edge of what she can do. If an adult always catches her, she doesn’t learn to catch herself.",
    "A review of outdoor “risky” play (mostly older children, lower-quality studies) linked it with more activity and better social skills, without more serious injuries.",
    "“Risky” here means soft falls and small challenges, never real hazards like heights, water, or traffic."],
   "refs": [R("Brussoni et al. 2015", DOI("10.3390/ijerph120606423"))]},
 ],
 "timeline": {"now": 1, "hint": "Each step can take days or weeks. She may skip around.", "steps": [
   {"label": "Standing alone", "note": "Done"},
   {"label": "A few steps alone", "note": "Now: toward you, falling into your arms"},
   {"label": "Walking more than crawling", "note": "Feet wide, arms up, lots of falls"},
   {"label": "Steady walker", "note": "Carries toys, turns, squats to play"},
   {"label": "Climbs on and off things", "note": "Couch, low steps, playground ladders"},
   {"label": "Runs (sort of) and kicks a ball", "note": "Usually around 18–24 months"}],
  "ruler": copy.deepcopy(W9["en"]["timeline"]["ruler"]),
  "footer": "Many walk well at 12–15 months; 16–18 is still normal. Ask the pediatrician if she isn’t walking alone by ~18 months."},
 "watch": [
  "<b>Loses skills</b> she had: stops pointing, waving, clapping, or turning to her name",
  "Stops pointing to ask or doesn’t look where you point",
  "By ~15 months: doesn’t look at a familiar thing when you name it, or doesn’t understand “give me” with your hand out",
  "By ~15 months: no tries at any words at all (CDC lists 1–2 word tries; mention it at the checkup)",
  "By ~18 months: not walking alone",
  "After a fall: vomiting, unusual sleepiness, won’t stop crying, or acting not like herself → call the doctor now",
  "Choking: can’t cough, cry, or breathe, or turns blue → call 911, start back blows/chest thrusts",
  "A swallowed <b>button battery or magnet</b>, even if she seems fine → ER now",
 ],
 "sources": [
  R("Harvard Center on the Developing Child: Serve and return", "https://developingchild.harvard.edu/science/key-concepts/serve-and-return/"),
  R("Romeo et al. 2018, Psychological Science: conversational turns and the brain", DOI("10.1177/0956797617742725")),
  R("Gilkerson et al. 2018, Pediatrics: language at 18–24 months and later outcomes", DOI("10.1542/peds.2017-4276")),
  R("Brushe et al. 2024, JAMA Pediatrics: screen time and parent–child talk", DOI("10.1001/jamapediatrics.2023.6790")),
  R("Bailey et al. 2017: persistence and fadeout of early boosts", DOI("10.1080/19345747.2016.1232459")),
  R("AAP 2014: literacy promotion (reading from infancy)", DOI("10.1542/peds.2014-1384")),
  R("Rady Children’s: developmental activities 12–18 months (PDF)", "https://www.rchsd.org/documents/2025/01/developmental-activities-12-18-months.pdf/"),
  R("Brussoni et al. 2015: risky outdoor play review", DOI("10.3390/ijerph120606423")),
  R("CDC: milestones by 15 months", "https://www.cdc.gov/act-early/milestones/15-months.html"),
  R("AAP/HealthyChildren: head injuries", "https://www.healthychildren.org/English/health-issues/injuries-emergencies/Pages/Head-Injury.aspx"),
  R("Reach Out and Read", "https://www.reachoutandread.org/"),
 ],
}

ZH = {
 "title": "第11周", "age": "13个月", "dates": "2026年11月30日–12月6日",
 "now": [
  "🚶 能自己站，还能自己迈几步了",
  "🧗 爬楼梯、滑滑梯、玩小宝宝的游乐设施都很有底气",
  "👉 会指着要东西，也会指给您看",
  "👏 会拍手、拜拜，会学大人的动作",
  "🦵 穿衣服会自己抬腿、伸胳膊",
  "🤫 这阵子不太爱开口 · 改用身体“说话”",
  "👀 爱观察，看明白了就自己琢磨怎么弄",
  "🏊 六月开始游泳",
  "✋ “我的！”她不同意就不给",
  "🍽️ 吃大人的饭，爱吃大块",
  "🦷 还爱往嘴里塞东西",
 ],
 "oneLiner": "13个月，刚学会走，用身体“说话”，靠看来学。这周只抓最要紧的基本功：<b>你来我往</b>（跟着她、接住、停一停）、<b>每天一起读书</b>、<b>大运动再升一级</b>。不教颜色、不认字、不逼说话。",
 "bigThree": [
  {"icon": "🎾", "title": "你来我往，一来一回", "sub": "全家都做 · 随时 · 爸爸也来", "roots": ["Secure", "Curious", "Kind"],
   "lines": [
    "<b>是什么：</b>就像抛接球。她“抛”过来：指一下、出个声、看您一眼、递给您个东西。您“接”住：看她看的地方，简单说一句，笑一笑。然后<b>等她下一个动作</b>。一来一回就算一轮，不用她说话。",
    "<b>什么时候：</b>醒着、在一起的时候都行。最顺手的：吃饭、洗澡、穿衣服、散步、接回家后在地上玩。",
    "<b>怎么做：</b>① <b>跟着她</b>：她在看什么、拿着什么。② <b>接住</b>：说出来、学她、或者帮她一下。③ <b>停一停，心里数到五</b>。大多数人都漏了这一步。④ 她回应了（看您、指一下、出个声），再来一轮。",
    "<b>可以这样说：</b>她指着小鸟 → “小鸟！Bird.”（停，数到五）她看您 → “飞走啦！”她递给您一块积木 → “谢谢！一块积木。”再递回去，等着。",
    "<b>别这样：</b>像解说员一样说个不停、一点空都不留；考她（“这是什么颜色？说‘球’！”）；她想引起您注意时您在刷手机。",
    "<b>爸爸看这里：</b>说您最顺口的语言就行。每天先抓三个时候：洗澡或穿衣服（“脚脚，foot”），散步一次、让她带路、她指什么您接什么，睡前读一本书。手机放到别的屋，趴地上陪她玩10分钟，就是很好的开始。",
   ],
   "refs": [R("哈佛大学儿童发展中心：你来我往（Serve and return，英文）", "https://developingchild.harvard.edu/science/key-concepts/serve-and-return/"),
            R("Gilkerson 等 2018，《儿科》：18–24个月时的对话轮次与多年后的语言和智力（英文）", DOI("10.1542/peds.2017-4276"))]},
  {"icon": "📚", "title": "每天一起读书", "sub": "短一点没关系 · 一天两三次", "roots": ["Curious", "Secure"],
   "lines": [
    "<b>什么时候：</b>白天几次，每次两到五分钟，睡前再安安静静读一两本。睡前这本交给爸爸。",
    "<b>怎么读：</b>她坐您腿上或挨着您。<b>让她自己翻</b>，跳着翻也行。您<b>聊图</b>，不用一个字一个字念。她指哪儿，您就说哪儿，加一点，停一停。",
    "<b>可以这样说：</b>“看，小熊睡着了。嘘——”（停一停）她指鸭子 → “鸭子！鸭子在游泳，跟你一样！”",
    "<b>现在合适的书：</b>结实的纸板书、翻翻书、实物照片书、简单的儿歌书、家里的相册。放一个矮篮子，摆三五本她够得着的，每周换几本。",
    "<b>放轻松：</b>她走开了就结束。啃书、翻来翻去、同一本看十遍，都很正常。",
   ],
   "refs": [R("美国儿科学会 2014：从婴儿期开始亲子共读（英文）", DOI("10.1542/peds.2014-1384")), R("Reach Out and Read（英文）", "https://www.reachoutandread.org/")]},
  {"icon": "🧗", "title": "大运动再升一级", "sub": "身体 · 一天几次", "roots": ["Brave", "Healthy", "Self-led"],
   "lines": [
    "<b>为什么：</b>楼梯、滑梯对她已经不难了。刚会走的宝宝，就是靠做“有点难”的事走得越来越稳。",
    "<b>这周试试：</b>在<b>草地、沙地、小坡（上坡下坡）</b>上走 · 走路时<b>手里拿着东西</b> · <b>推洗衣篮</b>（里面放几本书） · 沿着<b>平放在地上的木板</b>走，牵您一根手指 · 爬过<b>沙发垫堆</b> · <b>蹲下</b>捡球、站起来扔进沙发上的篮子 · 撞一撞、踢一踢<b>大软球</b> · 在矮台阶或马路牙子上<b>上一步、下一步</b>。",
    "<b>怎么陪：</b>一天挑一两个。站在能接住她的地方，但<b>让她晃一晃</b>，在软的地方坐个屁股墩也没事，平衡就是这么练出来的。她卡住了或真要受伤了再出手。",
    "<b>下沙发的规矩：</b>永远<b>脚先下</b>：转过身、趴着、腿往下滑。每次都说：“转过来，脚先下。”",
    "<b>可以这样说：</b>“上坡啦……下坡啦！”“你自己做到的！”摔了没事的话：“哎哟，坐下啦。再起来？”（语气平静，别惊叫）",
    "<b>安全：</b>木板只平放在地上；只爬矮的东西；楼梯上口装护栏；家具固定好；她还会往嘴里塞，木屑、小石子要盯紧。",
   ],
   "refs": [R("Rady 儿童医院：12–18个月发育小活动（PDF，英文）", "https://www.rchsd.org/documents/2025/01/developmental-activities-12-18-months.pdf/"),
            R("Brussoni 等 2015：户外“冒险”玩耍综述（英文）", DOI("10.3390/ijerph120606423"))]},
 ],
 "cards": [
  {"icon": "🦵", "title": "她现在：身体", "sub": "胆子大的新手走路选手", "roots": ["Brave", "Healthy"], "lines": [
    "她<b>能自己站、自己迈几步</b>，会爬楼梯，爱滑滑梯。13个月这样正好。",
    "刚会走的宝宝两脚分得很开、两手举高，常常摔。接下来几周，手会慢慢放下来，步子也会变大。",
    "<b>接下来：</b>走得比爬多、拿着玩具走、蹲着玩、自己上下沙发（一般15–18个月）。"]},
  {"icon": "🙌", "title": "她现在：用身体“说话”", "sub": "会指、会拍手、会学", "roots": ["Curious", "Kind"], "lines": [
    "她这阵子不太爱开口，没关系。她会<b>指</b>、会<b>拍手</b>、会<b>学</b>您的动作，穿衣服还会抬腿配合。这些都是在跟您交流。",
    "我们先停下练说话，跟着她的肢体语言走。她指一下、比一下，您就当她说了一整句话来回应。",
    "先听懂，后会说。留意她听到您说某样东西会不会去看，您伸手说“给我”她会不会给。"]},
  {"icon": "💛", "title": "她现在：情绪和自我", "sub": "“我的！”也很骄傲", "roots": ["Secure", "Self-led"], "lines": [
    "她知道自己想要什么，抓着不放（“我的！”）。这是有了自我，不是不乖。拿她手里的东西前，先问或者换。",
    "她特别喜欢看完自己来。出手帮忙前，多给她一点时间。",
    "她难受时：靠近她，简单说出她的感受（“你生气了，你想要那个。”），她愿意就抱抱。先跟着您平静下来，以后才学会自己平静。"]},
  {"icon": "🧭", "title": "1到3岁，什么最要紧", "sub": "什么其实不太要紧", "roots": ["Secure", "Curious"], "lines": [
    "<b>很要紧：</b>跟爱她的人你来我往、一起读书、自由玩、难过时有人安抚、有空间去探索。这些跟多年后的语言、自控力和自信都有关系。",
    "<b>长远看不太要紧：</b>几岁开口、会不会认颜色、知不知道玩具名字、认不认字母汉字。晚学的孩子会追上来，这些“抢跑”几年内大多就看不出差别了。",
    "<b>看发育里程碑只为一件事：</b>早点发现真问题（比如听力）。是检查，不是比赛。见下面“什么时候找医生”。"],
   "refs": [R("Bailey 等 2017：早期提前学的优势为什么常常消失（英文）", DOI("10.1080/19345747.2016.1232459"))]},
  {"icon": "📵", "title": "她在旁边，手机放下", "sub": "护住你来我往", "roots": ["Secure", "Kind"], "lines": [
    "这个年纪她自己不看屏幕，跟家人视频通话除外。",
    "更要紧的是<b>大人</b>的手机：一项针对12–36个月宝宝的大研究发现，家里屏幕时间越多，大人说的话越少，亲子之间的一来一回也越少。",
    "简单办法：吃饭、洗澡、陪玩时手机放篮子里。真要看，跟她说一声：“妈妈看一下就好。”看完就放下。"],
   "refs": [R("Brushe 等 2024，《美国医学会杂志·儿科》：屏幕时间与亲子对话（英文）", DOI("10.1001/jamapediatrics.2023.6790"))]},
  {"icon": "🗺️", "title": "接下来会怎样", "sub": "未来几个月", "roots": ["Curious", "Self-led"], "lines": [
    "到15个月左右，很多宝宝：能自己走几步、指着要东西、配上手势能听懂“给我”、能摞两样东西、会学别的小朋友、会试着说一两个词（中文英文都算）。",
    "很快会开始假装玩：喂娃娃吃饭、拿玩具电话“打电话”。家里备个玩具勺和娃娃就行。",
    "有问题记下来，15个月体检时问医生。"],
   "refs": [R("CDC：15个月发育里程碑（英文）", "https://www.cdc.gov/act-early/milestones/15-months.html")]},
 ],
 "daily": [
  "🎾 一来一回10轮以上：跟着她、接住、数到五",
  "👨 爸爸：洗澡或穿衣时聊一聊 + 睡前读一本",
  "📚 读书两三次，每次短短的，让她自己翻",
  "🧗 做一两个升级版大运动（坑洼路、推篮子、靠垫山、上下台阶）",
  "📵 吃饭、洗澡、陪玩时手机放篮子里",
  "🤟 吃、奶、吃完了、还要，边比边说",
  "🤝 拿她手里的东西前，先问或者换",
  "早晚刷牙（米粒大小的牙膏）",
 ],
 "todos": [
  "把这周的三件事给爸爸看（或者把这页发给他）",
  "书篮子：三五本纸板书放低处、她玩的地方，换几本新的",
  "找一块木板（2×4）或美纹纸胶带，在地上做“独木桥”",
  "找个洗衣篮给她推，里面放几本书，不容易翻",
  "准备一个大软球（比她头大、很轻）",
  "找一个附近有草地、小坡或沙子的公园",
  "饭桌旁放一个“手机篮”",
 ],
 "quiz": [
  {"q": "她指着小鸟，您说“小鸟！”，然后看着她等几秒。", "a": "do", "why": "停的那几秒就是轮到她了。她看您一眼、再指一下、出个声，都算回应。"},
  {"q": "您举起玩具问：“这是什么颜色？说‘红色’！”", "a": "dont", "why": "一考，聊天就断了。一起玩就好：“红色的小车！嘀嘀！”颜色以后自然就会了。"},
  {"q": "爸爸用自己最顺口的语言跟她说话，跟妈妈说的不一样也没关系。", "a": "do", "why": "每个人说自己最自然的语言，就是最好的输入。两种语言不会把她搞混。"},
  {"q": "她在草地上晃了晃、一屁股坐下，没受伤。您赶紧把她抱起来。", "a": "dont", "why": "淡定一点，让她自己起来：“哎哟，坐下啦。再起来？”在软的地方摔一下，就是在练平衡。"},
  {"q": "她下沙发时自己转过身、趴着、脚先滑下来。", "a": "do", "why": "这就是安全的下法。每次都说“脚先下”，慢慢就成习惯了。"},
  {"q": "读书时，您还没念完她就一直翻页。", "a": "do", "why": "让她带着走。她停在哪页就聊哪页。短短的、开心最重要，不用读完。"},
  {"q": "为了让她多听词，您从早到晚不停地解说。", "a": "dont", "why": "光听词没那么重要，一来一回才重要。说一句，留个空，让她回应。"},
 ],
 "scripts": [
  {"icon": "🎾", "when": "她指东西，或者递东西给您", "steps": [
    {"do": "顺着她的眼神看过去。", "say": "哦！你看见狗狗了。"},
    {"do": "多说一点点，然后数到五。", "say": "狗狗在睡觉。The dog is sleeping.（等一等）"},
    {"do": "她接下来做什么，您就接什么。", "say": "你在拍手！对，狗狗好开心。"}],
   "note": "不用她说话。看一眼、指一下、出个声、笑一笑，都是她的回合。"},
  {"icon": "👨", "when": "爸爸不知道跟她说什么", "steps": [
    {"do": "说自己在干什么。", "say": "爸爸在冲咖啡。好烫哦。"},
    {"do": "说她在干什么。", "say": "你在推篮子。推呀推！"},
    {"do": "学她，然后等。", "say": "（她拍手）拍拍手！（等一等）"}],
   "note": "越短越简单越好，什么语言都行。说完停一停。"},
  {"icon": "🤕", "when": "她晃了晃，摔在软的地方", "steps": [
    {"do": "先别慌，看看她的脸。", "say": "哎哟，坐下啦。"},
    {"do": "没事的话，叫她再来。", "say": "再起来？我就在这儿。"},
    {"do": "她哭了，先安抚。", "say": "吓了一跳吧，妈妈抱抱。"}],
   "note": "您脸上平静，她就知道可以接着试。"},
  {"icon": "🛋️", "when": "她要下沙发或下床", "steps": [
    {"do": "轻轻帮她转过来，趴着。", "say": "转过来……"},
    {"do": "让腿先往下滑。", "say": "脚先下！"},
    {"do": "为她高兴。", "say": "你自己下来啦！"}],
   "note": "每次说一样的话，很快她就会自己转身了。"},
 ],
 "details": [
  {"icon": "🧠", "title": "为什么一来一回比说多少词更重要", "sub": "研究怎么说", "roots": ["Curious"], "lines": [
    "一项针对4–6岁孩子的研究发现，家里<b>一来一回的对话轮次</b>越多，大脑语言区越活跃；光是听到的词多，关系没那么大。",
    "另一项研究在宝宝18–24个月时录音：那时对话轮次多的孩子，到9–14岁时语言和思维测试分数更好。",
    "这两项都只是<b>相关</b>，不能证明因果，也都是单个研究。但跟很多别的研究方向一致：温暖、及时回应的交流，是儿童发展里最站得住的结论之一。"],
   "refs": [R("Romeo 等 2018，《心理科学》（英文）", DOI("10.1177/0956797617742725")), R("Gilkerson 等 2018，《儿科》（英文）", DOI("10.1542/peds.2017-4276"))]},
  {"icon": "🤸", "title": "为什么让她晃一晃", "sub": "小风险，大收获", "roots": ["Brave", "Healthy"], "lines": [
    "平衡是在“刚好有点难”的地方练出来的。大人每次都接住，她就学不会自己稳住。",
    "一篇关于户外“冒险”玩耍的综述（多是大一点的孩子，研究质量一般）发现，这样玩的孩子更爱动、社交更好，严重受伤并没有变多。",
    "这里说的“冒险”是软软地摔一下、小小的挑战，绝不是高处、水边、马路这种真危险。"],
   "refs": [R("Brussoni 等 2015（英文）", DOI("10.3390/ijerph120606423"))]},
 ],
 "timeline": {"now": 1, "hint": "每一步可能要几天到几周，也可能跳着来。", "steps": [
   {"label": "自己站", "note": "已经会了"},
   {"label": "自己迈几步", "note": "现在：朝着您走，扑进您怀里"},
   {"label": "走得比爬多", "note": "两脚分开、两手举高，常常摔"},
   {"label": "走得稳", "note": "拿着玩具走、会转弯、蹲下玩"},
   {"label": "爬上爬下", "note": "沙发、矮台阶、游乐场小梯子"},
   {"label": "（有点像）跑、会踢球", "note": "一般18–24个月"}],
  "ruler": copy.deepcopy(W9["zh"]["timeline"]["ruler"]),
  "footer": "很多宝宝12–15个月走得稳，16–18个月才会也正常。到18个月左右还不能自己走，问问儿科医生。"},
 "watch": [
  "<b>会的本事没了</b>：不指了、不拜拜、不拍手了，叫名字也不回头",
  "不再指着要东西，或者您指东西她不顺着看",
  "到15个月左右：您说一样熟悉的东西她不去看，或者您伸手说“给我”她听不懂",
  "到15个月左右：一个词都没试着说过（CDC 列的是试着说一两个词；体检时提一下）",
  "到18个月左右：还不能自己走",
  "摔了以后：呕吐、特别想睡、哭个不停、跟平时不一样 → 马上打电话找医生",
  "噎住：咳不出、哭不出、喘不上气或嘴唇发紫 → 打911，马上拍背/压胸",
  "吞了<b>纽扣电池或磁铁</b>，哪怕看着没事 → 马上去急诊",
 ],
 "sources": [
  R("哈佛大学儿童发展中心：你来我往（英文）", "https://developingchild.harvard.edu/science/key-concepts/serve-and-return/"),
  R("Romeo 等 2018，《心理科学》：对话轮次与大脑（英文）", DOI("10.1177/0956797617742725")),
  R("Gilkerson 等 2018，《儿科》：18–24个月的语言环境与日后发展（英文）", DOI("10.1542/peds.2017-4276")),
  R("Brushe 等 2024，《美国医学会杂志·儿科》：屏幕时间与亲子对话（英文）", DOI("10.1001/jamapediatrics.2023.6790")),
  R("Bailey 等 2017：早期优势的保持与消退（英文）", DOI("10.1080/19345747.2016.1232459")),
  R("美国儿科学会 2014：从婴儿期开始读书（英文）", DOI("10.1542/peds.2014-1384")),
  R("Rady 儿童医院：12–18个月发育小活动（PDF，英文）", "https://www.rchsd.org/documents/2025/01/developmental-activities-12-18-months.pdf/"),
  R("Brussoni 等 2015：户外“冒险”玩耍综述（英文）", DOI("10.3390/ijerph120606423")),
  R("CDC：15个月发育里程碑（英文）", "https://www.cdc.gov/act-early/milestones/15-months.html"),
  R("美国儿科学会家长网：头部摔伤（英文）", "https://www.healthychildren.org/English/health-issues/injuries-emergencies/Pages/Head-Injury.aspx"),
  R("Reach Out and Read（英文）", "https://www.reachoutandread.org/"),
 ],
}

for L, B in (("en", EN), ("zh", ZH)):
    B["ruler"] = None; del B["ruler"]
    B["timeline"]["ruler"]["age"] = 13
    B["signs"] = signs(L)
    B["plays"] = plays(L)

def shape(a, b, path="root"):
    assert type(a) == type(b), path
    if isinstance(a, dict):
        assert set(a) == set(b), (path, set(a) ^ set(b))
        for k in a: shape(a[k], b[k], path + "." + k)
    elif isinstance(a, list):
        assert len(a) == len(b), (path, len(a), len(b))
        for i, (x, y) in enumerate(zip(a, b)): shape(x, y, f"{path}[{i}]")
shape(EN, ZH)
for x, y in zip(EN["plays"], ZH["plays"]): assert x["id"] == y["id"]
blob = json.dumps([EN, ZH], ensure_ascii=False)
for bad in ["Melody", "Wenlong", "Love", "Nov 5", "11月5", "小红书", "daycare-first", "milk-at-one", "family way", "家庭教养"]:
    assert bad not in blob, bad

OUT = {"id": "week-11", "emoji": "🎾", "start": "2026-11-30", "end": "2026-12-06", "perLang": True, "videos": {}, "en": EN, "zh": ZH}
json.dump(OUT, open("weeks/week-11.json", "w"), ensure_ascii=False, indent=1)

html = open("week-09.html").read().replace('data-week="week-09"', 'data-week="week-11"')
open("week-11.html", "w").write(html)

W = json.load(open("weeks/weeks.json"))
W = [w for w in W if w["id"] != "week-11"]
W.append({"id": "week-11", "file": "week-11.html", "emoji": "🎾", "start": "2026-11-30", "end": "2026-12-06",
  "en": {"title": "Week 11", "age": "13 months", "dates": "Nov 30 – Dec 6, 2026", "tagline": "Back-and-forth turns (Daddy too) · read together every day · harder movement play"},
  "zh": {"title": "第11周", "age": "13个月", "dates": "2026年11月30日–12月6日", "tagline": "你来我往（爸爸也来）· 每天一起读书 · 大运动升级"}})
json.dump(W, open("weeks/weeks.json", "w"), ensure_ascii=False, indent=1)
print("ok", len(EN["plays"]), "plays")
