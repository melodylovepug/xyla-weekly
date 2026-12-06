# Week 12 (Mon Dec 7 – Sun Dec 13, 2026) generator. Built from week-11.json (plays + signs carried over).
# ENGLISH ONLY (Melody's rule since Nov 26, 2026: new pages are English only). The page locks itself with
# <html lang="en" data-site-lang="en">; app.js falls back to `en` everywhere (d[lang] || d.en).
# Sheet (Dec 6): mastered = one-hand-walk only (already dropped in Wk 11); notes empty.
# Mama's Dec 6 update: walks smoothly indoors (even carrying weight), outdoors still wants a hand; starting to
# understand names; knows Daddy on video calls; point-reading pen "play another one?"; knocks on the door when
# she hears they're going out; stands on a chair to watch at the kitchen counter; plays near other kids
# around the same toy. Baby brother just arrived (public page: "baby brother" only, no name/date/details).
# Big 3: outdoor walking (hand → a few steps on her own), names in everyday moments (understanding, not
# drilling), little helper jobs (door knock routine + a safe way to see the counter).
# New sign: HELP (assets/signs/help.svg, our own drawing). No videos.
import json, copy

W11 = json.load(open("weeks/week-11.json"))
OLD = {p["id"]: p for p in W11["en"]["plays"]}


def P(i, emoji, name, how, roots, t):
    return {"id": i, "emoji": emoji, "name": name, "how": how, "roots": roots, "time": t}


# ---------- plays ----------
DROP = {
    "couch-to-mama",  # outgrown: she walks smoothly indoors now
}
# carried plays: id -> None (keep text) or new `how` text (harder / refreshed version, same id)
CARRY = {
    "bumpy-walk": "Outside, walk together on <b>grass, sand, a gentle slope, or a bumpy path</b>. Start with her holding your hand, then just one of your fingers. Let her pick the way and go slowly. Watch for pebbles and wood chips, because she still puts things in her mouth. (Wk 11, harder)",
    "carry-walk": "Give her something to carry on a walk outside: a small bag, a toy, or a water bottle. She already carries things easily indoors, so outside is the next step. Ask her: “Can you carry your bag to the bench?” (Wk 11, harder)",
    "basket-push": None,
    "floor-beam": "Walk along a low curb or a line on the sidewalk while she holds your finger. Indoors, a strip of tape on the floor works too. Keep it flat or very low, never raised up high. (Wk 11)",
    "cushion-mountain": None,
    "squat-and-drop": None,
    "big-ball-kick": None,
    "step-on-off": "Find a low, sturdy step, like a curb or the bottom stair. She steps up and down while holding one of your fingers. When that is easy, let her try it without your hand while you stand right next to her. (Wk 11)",
    "dad-floor-time": "When Daddy is home, he spends 10 minutes on the floor with his phone in another room. He follows what she does: he looks at what she picks up, names it, and waits for her. There is no teaching. If she climbs on him, he can be a mountain. (Wk 11)",
    "bath-talk": "During bath and dressing, name the things she is looking at or touching, then pause: “Your duck. The duck is wet.” Sometimes ask with two choices close by: “Where is your foot?” If she looks or points, cheer for it. If she doesn’t, just show her: “Here is your foot!” (Wk 11, now with names)",
    "playground-mission": None,
    "bring-it": "Ask her to bring something to someone across the room or across the yard: “Can you bring the ball to Mama?” She now understands more names, so you can name the thing and the person. Point to help if she needs it. (Wk 4, harder)",
    "point-name-walk": None,
    "pen-book-turns": "When a song on the talking pen ends, ask: “Another one?” Then wait. Let her walk over and point to choose the next one. Name what she picked: “The duck song!” If she walks away, she is done, and that is fine. (Wk 3, now “another one?”)",
    "echo-and-add": None,
    "family-photo-book": "Look at family photos together, and keep one photo of Daddy where she can reach it. “Where is Daddy? There he is!” Grandparents too: “Where is Nainai?” (Wk 4)",
    "quiet-board-book": None,
    "this-or-that": "Hold up two things and ask which one she wants: “Banana or cracker?” A reach, a look, or a point is her answer. Name what she picked and give it to her. (Wk 3)",
    "cup-shuffle": None,
    "stack-crash": None,
    "lid-lab": None,
    "freeze-dance": None,
    "rhythm-copy": None,
    "gesture-songs": None,
    "copy-me": None,
    "wipe-up-helper": None,
    "solo-play-checkins": None,
    "water-table": None,
    "point-honor": None,
    "faucet-pour": None,
    "in-and-out": None,
    "cup-sips": None,
    "swim-bath-pour": None,
    "mouth-ok-basket": None,
    "mirror-signs": "In front of a mirror, make the signs EAT, MILK, ALL DONE, MORE, and the new one, HELP. Go slowly and say each word. Copy whatever she does back to her. (Wk 7)",
    "hat-on-off": None,
    "posting-box": None,
    "tube-ball-drop": None,
    "big-sticker": None,
    "sticky-wall": None,
    "pipe-colander": None,
    "bubbles-more": None,
    "ready-set-go": None,
    "open-help-jar": "Put a favorite toy in a clear jar she can’t open, hand it to her, and wait. When she brings it to you, say “Help? You need help!” and make the HELP sign, then open it right away. Don’t wait for a word or a sign from her. (Wk 9, now with the HELP sign)",
    "show-me-basket": None,
    "stack-cups": None,
    "tower-steps": None,
    "trade-and-back": None,
    "first-scribble": None,
    "shape-sorter-circle": None,
    "sock-helper": None,
    "nature-basket": None,
    "book-pick": None,
    "watch-try-tools": None,
    "knob-puzzle": None,
    "light-switch": None,
}
assert set(OLD) - DROP == set(CARRY), (set(OLD) - DROP) ^ set(CARRY)

NEW = [
    P("finger-to-free", "🫱", "From your finger to a few steps on her own",
      "Outside, on flat ground first. She holds one of your fingers. After a few steps, let go, take two steps ahead, kneel down, and open your arms: “Come to Mama!” When she reaches you, give her a big hug. Next time, kneel a little farther away. If she asks for your hand, give it to her. She will try again when she is ready.",
      ["Brave", "Secure"], "10 min"),
    P("my-own-bag", "🎒", "Her own little bag",
      "Give her a small, light bag with one or two things inside, like a snack box or a little toy. She carries it from the door to the car, or from the car to the park bench. Carrying something can actually help new walkers keep their balance, and it gives her an important job.",
      ["Self-led", "Healthy"], "per outing"),
    P("where-is-it", "🔎", "“Where is the ball?” (two choices)",
      "Put two things she knows in front of her, like a ball and a cup. Ask: “Where is the ball?” and wait. If she looks or points at the ball, say “Yes, the ball!” If she picks the cup, just say “That’s the cup. Here is the ball,” and keep playing. Only two or three rounds. It is a game, not a test.",
      ["Curious", "Kind"], "3 min"),
    P("door-knock-job", "🚪", "Knock, knock, we’re going out",
      "Before you go out, tell her the steps: “We’re going outside. Shoes, then door.” She carries her shoes to you. When you are ready, she knocks on the door and helps push it open. Use the same words every time so she knows what comes next.",
      ["Self-led", "Secure"], "every outing"),
    P("counter-helper", "🥬", "Little kitchen helper",
      "She stands in a learning tower with sides, or you hold her on your hip, while nothing on the stove is on. Give her one simple job: rinse a vegetable in a bowl of water, tear lettuce, stir cold food, or put pieces into a bowl. You stay right next to her the whole time. Keep knives, hot pans, and the stove far away.",
      ["Self-led", "Kind"], "5 min"),
    P("two-of-the-same", "🚗", "Two of the same toy",
      "When she plays near another child, bring two of the same toy, like two balls, two cars, or two shovels. Sit with her and say what each child is doing: “You have a car. Your friend has a car too.” Playing side by side is exactly right at her age. Nobody has to share yet.",
      ["Kind", "Secure"], "playdates"),
    P("daddy-video-show", "📱", "Show Daddy on the video call",
      "Keep calls short, around five to ten minutes. Before the call, pick one thing she can show Daddy, like a new toy, her shoes, or a book. During the call, Daddy sings one song or plays peekaboo, and she can wave and blow kisses. End the call before she gets fussy: “Bye-bye, Daddy!”",
      ["Secure", "Kind"], "5–10 min"),
    P("brother-helper", "👶", "Big sister’s little jobs",
      "Let her help with the baby in tiny ways: bring a diaper, hand you a burp cloth, or gently touch the baby’s foot. Thank her: “Thank you, big sister. You’re a good helper.” If she isn’t interested, that’s fine too. She doesn’t have to help.",
      ["Kind", "Secure"], "1–2 min"),
]


def plays():
    out = [copy.deepcopy(p) for p in NEW]
    for pid, p in OLD.items():
        if pid in DROP:
            continue
        q = copy.deepcopy(p)
        if CARRY[pid]:
            q["how"] = CARRY[pid]
        q["how"] = q["how"].replace("(XHS 贴纸 favorite)", "(XHS sticker favorite)")  # English-only page
        out.append(q)
    return out


# ---------- signs ----------
def signs():
    s = copy.deepcopy(W11["en"]["signs"])
    s["intro"] = ("Four signs to keep going: <b>EAT</b>, <b>ALL DONE</b>, <b>MILK</b>, and <b>MORE</b>. "
                  "This week we add one new sign: <b>HELP</b>. She often brings you things she can’t open or reach, so HELP fits right into her day. "
                  "Use the signs in real moments, say the word every time, and treat any rough try as if she said it.")
    s["items"].append({
        "id": "help", "emoji": "🤝", "name": "HELP (new)", "sub": "Jars, shoes, things she can’t reach",
        "lines": [
            "<b>How:</b> make a fist with your thumb pointing up. Rest it on the flat, open palm of your other hand. Then lift both hands up together a little.",
            "<b>When:</b> any time she brings you something she can’t open or do herself, like a jar, a toy that is stuck, or her shoes. Say “Help? Mama will help,” make the sign, and then help her right away.",
            "<b>On her body:</b> sometimes gently put her fist on your open hand and lift them together while you say “help.”",
        ],
        "images": [{
            "src": "assets/signs/help.svg",
            "alt": "HELP sign: 1, a fist with the thumb pointing up rests on the flat, open palm of the other hand; 2, both hands lift up together.",
            "caption": "① Thumbs-up fist on your flat palm → ② lift both hands up together.",
        }],
    })
    s["cards"][0]["lines"][2] = "<b>Everyone does it the same way</b>: Mama, Daddy, grandparents, and anyone else who cares for her. Same hand shape, same moments."
    s["cards"][1]["lines"][0] = "Most babies make a first sign after <b>weeks to a couple of months</b> of steady modeling, often around 12 to 15 months."
    s["cards"].append({
        "icon": "📎", "title": "Where the HELP sign comes from", "sub": "ASL dictionary", "roots": ["Curious"],
        "lines": ["This is the standard American Sign Language sign for HELP. Some signers use a looser fist, and either way is fine. What matters most is that everyone in the family does it the same way."],
        "refs": [{"label": "Lifeprint ASL dictionary: HELP", "url": "https://www.lifeprint.com/asl101/pages-signs/h/help.htm"}],
    })
    return s


R = lambda label, url: {"label": label, "url": url}
DOI = lambda d: "https://doi.org/" + d

REF = {
    "carry": R("Karasik et al. 2012, Developmental Psychology: 13-month-old walkers fell less often while carrying things", DOI("10.1037/a0026040")),
    "kinedu": R("Kinedu (parent app blog): carrying things while learning to walk", "https://www.kinedu.com/blog/holding-objects-during-first-steps"),
    "lovevery_carry": R("Lovevery blog: why toddlers love collecting and carrying things", "https://blog.lovevery.com/child-development/collecting-and-transporting/"),
    "outdoors": R("Words for Life: exploring the outdoors with a toddler (uneven ground builds strength)", "https://wordsforlife.org.uk/activities/exploring-the-outdoors-with-your-baby-or-toddler/"),
    "aap_safety": R("AAP / HealthyChildren: safety for your child, 1 to 2 years (chairs by the counter, kitchen while cooking)", "https://www.healthychildren.org/English/ages-stages/toddler/Pages/Safety-for-Your-Child-1-to-2-Years.aspx"),
    "kh_falls": R("KidsHealth: preventing falls at home", "https://kidshealth.org/en/parents/safety-falls.html"),
    "tower_manual": R("The Learning Tower Company: Original Convertible Learning Tower instructions (PDF). “For children no younger than 12 months who can stand unaided”", "https://cdn.shopify.com/s/files/1/0508/5498/5914/files/The_Original_-_Convertible_Learning_Tower_-_Welcome_Letter_Instructions_-_Mk_3_V1.pdf"),
    "tower_age": R("Piccalio (tower maker): when toddlers can start using a toddler tower", "https://piccalio.com/blogs/journal/when-can-toddlers-start-using-a-toddler-tower-a-parent-s-guide"),
    "kitchen": R("Lovevery blog, by a Montessori parent (@BringingUpBabe): how to set up the kitchen for a toddler", "https://lovevery.com/community/blog/child-development/how-to-montessori-your-kitchen-by-bringingupbabe/"),
    "naeyc_kitchen": R("NAEYC: “I helped Mama too!” Cooking with a tiny helper", "https://www.naeyc.org/resources/blog/i-helped-mama-too-cooking-tiny-helper"),
    "parallel": R("Lovevery blog: helping toddlers with parallel play (two of the same toy, no forced sharing)", "https://blog.lovevery.com/child-development/how-to-help-your-toddler-get-the-most-from-parallel-play/"),
    "aap_video": R("AAP: tips for video chatting with infants and toddlers", "https://www.aap.org/en/patient-care/media-and-children/center-of-excellence-on-social-media-and-youth-mental-health/qa-portal/qa-portal-library/qa-portal-library-questions/tips-for-video-chatting-with-infants-and-toddlers/"),
    "lovevery_video": R("Lovevery blog: 10 tips for better video chats with toddlers", "https://blog.lovevery.com/child-development/10-tips-and-activities-for-better-video-chats-with-toddlers/"),
    "aap_sibling": R("AAP / HealthyChildren: preparing your family for a new baby (toddlers)", "https://www.healthychildren.org/English/ages-stages/prenatal/Pages/Preparing-Your-Family-for-a-New-Baby.aspx"),
    "kh_sibling": R("KidsHealth: helping your child with a new sibling", "https://kidshealth.org/en/parents/sibling-prep.html"),
    "cdc15": R("CDC: milestones by 15 months", "https://www.cdc.gov/act-early/milestones/15-months.html"),
    "serve": R("Harvard Center on the Developing Child: serve and return", "https://developingchild.harvard.edu/science/key-concepts/serve-and-return/"),
    "aap_read": R("AAP 2014: reading together from infancy (policy)", DOI("10.1542/peds.2014-1384")),
    "ror": R("Reach Out and Read", "https://www.reachoutandread.org/"),
    "head": R("AAP / HealthyChildren: head injuries", "https://www.healthychildren.org/English/health-issues/injuries-emergencies/Pages/Head-Injury.aspx"),
    "pathways": R("Pathways.org: motor skills", "https://pathways.org/topics-of-development/motor-skills/"),
    "lifeprint": R("Lifeprint ASL dictionary: HELP", "https://www.lifeprint.com/asl101/pages-signs/h/help.htm"),
}

EN = {
    "title": "Week 12",
    "age": "13 months",
    "dates": "Dec 7 – 13, 2026",
    "now": [
        "🚶 Walks smoothly indoors, even while carrying things",
        "🤝 Outside, she still likes to hold Mama’s hand",
        "🧠 Starting to understand the names of things",
        "📱 Knows Daddy on video calls",
        "🎵 Walks over to the talking pen to choose “another one”",
        "🚪 Knocks on the door when she hears you’re going out",
        "👀 Wants to stand up high and watch what grown-ups do at the counter",
        "🧸 Plays near other kids with the same toy",
        "👉 Points to ask, claps, and copies what you do",
        "🥄 Uses a spoon and stacks two blocks",
        "👶 Just became a big sister",
    ],
    "oneLiner": "Thirteen months: a smooth walker indoors who still wants a hand outside, and who is starting to understand the names of things. This week is about <b>walking outside with more confidence</b>, <b>naming things in everyday moments</b>, and <b>little jobs she can do herself</b>. Daily reading, free play, and lots of comfort stay the same. Her baby brother has just arrived, so keeping her days steady matters most.",
    "bigThree": [
        {
            "icon": "🌿", "title": "Walking outside: from your hand to a few steps on her own",
            "sub": "Once or twice a day · parks, paths, sand",
            "roots": ["Brave", "Healthy", "Self-led"],
            "lines": [
                "<b>Why:</b> indoors she walks smoothly. Outside, the ground is bumpy and the space is big, so she asks for your hand. That is normal. She needs practice on real ground, with you close by.",
                "<b>When:</b> on one outing a day, at a park, on a path, or on the beach. Choose a time when she is rested and fed.",
                "<b>How, step by step:</b> First, she holds your whole hand. Next, she holds just one of your fingers. Then, on flat ground, let go, take two steps ahead, kneel down, and open your arms so she walks to you. Over the week, try grass, sand, gentle slopes, and stepping down a curb while she holds your hand.",
                "<b>Give her something to carry:</b> a small bag, a toy, or a water bottle. A study found that 13-month-old walkers fell less often while carrying things, and it makes her feel important.",
                "<b>What to say:</b> “The grass is bumpy. Let’s walk slowly.” “You can walk to Mama!” If she sits down, stay calm and say: “You sat down. Up again?”",
                "<b>If she asks for your hand, give it to her.</b> Feeling safe with you is what helps her let go next time. Don’t push her to walk alone.",
                "<b>Stay safe:</b> always hold hands near streets and parking lots. Watch her closely near water, and pick up pebbles or wood chips before they go in her mouth.",
            ],
            "refs": [REF["carry"], REF["outdoors"]],
        },
        {
            "icon": "🔎", "title": "Name things in everyday moments",
            "sub": "Bath, dressing, meals, the talking pen",
            "roots": ["Curious", "Kind", "Secure"],
            "lines": [
                "<b>Why:</b> she is starting to understand the names of things. She learns names best when you say them during real moments together, not from drills or flash cards.",
                "<b>When:</b> during the bath, while dressing, at meals, and during walks. These are moments you already share every day.",
                "<b>How:</b> name what she is looking at or holding, then pause and wait for her: “Your sock. A blue sock.” Now and then, play “Where is it?” with only two things: “Where is the ball?” Then wait. If she looks or points, cheer for it. If she doesn’t, just show her and keep going. Two or three rounds is plenty.",
                "<b>The talking pen:</b> when a song ends, ask “Another one?” and wait. Let her walk over and point to the next one. Name what she chose: “The duck song!” When she walks away, she is done.",
                "<b>What to say:</b> “Bath time. Here is your duck.” (pause) “Where is your foot? There it is!” “Another one? You picked the bus song!”",
                "<b>Not this:</b> long quizzes, “Say ball!”, or testing colors and letters. If she gets one “wrong,” just name it and move on.",
            ],
            "refs": [REF["serve"], REF["cdc15"]],
        },
        {
            "icon": "🧑‍🍳", "title": "Little jobs: the door routine and the kitchen counter",
            "sub": "Every outing · a few minutes in the kitchen",
            "roots": ["Self-led", "Kind", "Healthy"],
            "lines": [
                "<b>The door routine:</b> she already knocks on the door when she hears you are going out. Tell her the steps each time with the same words: “We’re going outside. Shoes, then door.” She carries her shoes to you, knocks, and helps push the door open.",
                "<b>Standing on a chair is not safe.</b> She likes to stand on a chair to see what you do at the kitchen counter. A regular chair can tip or she can step off the edge, and falls are one of the most common reasons toddlers get hurt. Please move chairs away from the counter.",
                "<b>A safe way to watch and help:</b> use a learning tower, which is a kitchen helper stool with sides all around. Always stay right next to her. Keep her away from the stove, knives, and hot pans. It is best to do this when nothing is cooking on the stove.",
                "<b>If you buy one:</b> check the label. Many towers are labeled for 18 months and up. Choose one labeled for 12 months and up, for a child who can stand on her own, with sides on all four sides. Push it against the counter so it can’t tip.",
                "<b>Without a tower (for example, in a rental kitchen):</b> hold her on your hip while you show her, or bring the job down to her: a bowl of water and a vegetable on a towel on the floor, or at a low table.",
                "<b>Easy jobs for her:</b> rinse a vegetable in a bowl of water, tear lettuce, stir cold food, or put pieces into a bowl.",
                "<b>What to say:</b> “You want to see! Let’s get your helper stool.” “Your job: put the lettuce in the bowl.” “Thank you, helper!”",
            ],
            "refs": [REF["aap_safety"], REF["tower_manual"], REF["kitchen"]],
        },
    ],
    "cards": [
        {
            "icon": "🦵", "title": "Where she is now: body", "sub": "Smooth indoors, careful outside",
            "roots": ["Brave", "Healthy"],
            "lines": [
                "She walks smoothly indoors and can even carry heavier things while she walks. That is a big step since last month.",
                "Outside she walks less and asks for your hand. Bumpy ground, slopes, and wide-open spaces are harder, and many new walkers feel less sure outside at first.",
                "<b>Heading toward:</b> walking outside on her own, squatting to pick things up and standing back up, and climbing on and off low things. Many toddlers do this by around 15 to 18 months.",
            ],
            "refs": [REF["pathways"]],
        },
        {
            "icon": "🧠", "title": "Where she is now: understanding", "sub": "Names, routines, and Daddy",
            "roots": ["Curious", "Secure"],
            "lines": [
                "She is starting to understand the names of things. It is still a little vague, and that is exactly how it starts. Understanding comes before talking.",
                "She knows routines now. When she hears you are going out, she walks to the door and knocks. That means she understands your words and can guess what comes next.",
                "She recognizes Daddy on video calls. That is a real skill at her age.",
                "With the talking pen, she walks over and points again when you ask for another song. That is a real back-and-forth turn, and she is the one starting it.",
            ],
        },
        {
            "icon": "👶", "title": "Her baby brother is here", "sub": "Keep her days steady",
            "roots": ["Secure", "Kind"],
            "lines": [
                "Use simple words: “This is your baby brother.” “Baby is crying. Mama will help him, and then it’s your turn.”",
                "<b>Keep her routines the same</b>: the same meals, naps, bedtime, and walks. Give her a little time with just Mama each day, even ten minutes, with the baby looked after by someone else.",
                "<b>Let her help in tiny ways</b> if she wants to, like bringing a diaper or touching the baby’s foot gently. Thank her for helping.",
                "<b>Expect some clinginess</b>, more crying, or wanting to be carried. That is normal. She is checking that she is still loved. Give her extra hugs instead of telling her to act like a big girl.",
            ],
            "refs": [REF["aap_sibling"], REF["kh_sibling"]],
        },
        {
            "icon": "🧸", "title": "Playing near other kids", "sub": "Side by side is right on time",
            "roots": ["Kind", "Secure"],
            "lines": [
                "She plays near other kids with the same toy. At her age, children play next to each other more than with each other, and they learn a lot by watching.",
                "<b>Bring two of the same toy</b> when you can, like two balls or two shovels. It is not fair to expect toddlers to share one toy yet.",
                "<b>Say what is happening:</b> “You have the ball. She has a ball too.” If she grabs, calmly give it back and offer her the other one: “That’s his. Here’s yours.”",
                "Don’t force her to share. Taking turns comes later, around age two to three.",
            ],
            "refs": [REF["parallel"]],
        },
        {
            "icon": "📚", "title": "Keep reading every day", "sub": "Short times, she points",
            "roots": ["Curious", "Secure"],
            "lines": [
                "Read two or three short times a day, plus a book at bedtime. Sturdy board books with clear pictures work best, because she can point.",
                "She turns the pages. You talk about the pictures, name what she points at, and then pause for her.",
                "Now that she understands names, sometimes ask “Where is the dog?” and wait. If she points, cheer for it. If she doesn’t, point together.",
                "When she walks away, the book is done.",
            ],
            "refs": [REF["aap_read"], REF["ror"]],
        },
        {
            "icon": "💛", "title": "Free play and comfort", "sub": "Still the basics",
            "roots": ["Secure", "Self-led"],
            "lines": [
                "Give her time every day to play the way she wants, with a few simple toys and you nearby. She loves watching and figuring out how things work, so let her take her time before you step in.",
                "When she is upset, get close, name the feeling in a few words (“You’re sad. You wanted Mama.”), and hold her if she wants. This week, with a new baby at home, she may need this more often.",
            ],
        },
    ],
    "daily": [
        "🌿 One outing with walking on grass, sand, or a slope, plus a few steps on her own toward you",
        "🎒 She carries something on the walk (a small bag or a toy)",
        "🔎 Name things during bath, dressing, and meals, then pause",
        "📚 Two or three short book times; she turns the pages",
        "🚪 Same words before going out: “Shoes, then door”",
        "💛 Ten minutes of just Mama and Xyla time",
        "🤟 EAT, MILK, ALL DONE, MORE, and HELP, saying the word each time",
        "Brush teeth twice (a smear of toothpaste the size of a grain of rice)",
    ],
    "todos": [
        "Move kitchen chairs away from the counter so she can’t climb up on them",
        "Decide on a safe way for her to watch at the counter: a learning tower labeled for 12 months and up, or your hip, or a low table",
        "Pick a small, light bag she can carry on walks",
        "Find a park with grass, a gentle slope, or sand nearby",
        "Get two of the same toy for playdates (two balls, two cars, or two shovels)",
        "Put a photo of Daddy where she can reach it",
        "Plan a time for short video calls with Daddy, before she gets tired",
    ],
    "quiz": [
        {"q": "She wants to see what you’re cooking, so you let her stand on a kitchen chair next to you.",
         "a": "dont", "why": "A regular chair can tip or she can step off the edge. Use a learning tower with sides, hold her on your hip, or bring the job down to a low table."},
        {"q": "On a walk outside, she reaches for your hand. You give it to her.",
         "a": "do", "why": "Feeling safe with you helps her try on her own later. Next time, try one finger, then a few steps to you."},
        {"q": "You ask “Where is the ball?” She points at the cup. You say “No! Try again.”",
         "a": "dont", "why": "Keep it a game, not a test. Say “That’s the cup. Here is the ball!” and keep playing."},
        {"q": "Another child takes the toy she was playing with. You bring her a second toy just like it.",
         "a": "do", "why": "Two of the same toy makes side-by-side play easy. Toddlers aren’t ready to share yet."},
        {"q": "Before going out, you say the same words each time: “Shoes, then door,” and she knocks on the door.",
         "a": "do", "why": "Knowing what comes next makes her feel safe, and having a job makes her proud."},
        {"q": "With the new baby home, you skip her walks and book times for a while.",
         "a": "dont", "why": "Her usual routines are what make her feel secure right now. Keep them, even if they are shorter."},
        {"q": "A video call with Daddy goes on for half an hour while she gets fussy.",
         "a": "dont", "why": "Short calls work better. Five to ten minutes, a song or peekaboo, and a happy goodbye before she gets tired."},
    ],
    "scripts": [
        {"icon": "🚪", "when": "Getting ready to go outside", "steps": [
            {"do": "Tell her what is happening.", "say": "We’re going outside."},
            {"do": "Give her the first job.", "say": "Shoes first. Can you bring your shoes?"},
            {"do": "Give her the door job.", "say": "Now the door. Knock, knock! Push!"},
        ], "note": "Use the same words every time. The routine helps her know what comes next."},
        {"icon": "🪑", "when": "She climbs on a chair to see the counter", "steps": [
            {"do": "Lift her down calmly. Don’t scold.", "say": "You want to see! Chairs are for sitting."},
            {"do": "Offer a safe way to watch.", "say": "Come up on Mama’s hip. Look, I’m washing carrots."},
            {"do": "Give her a small job.", "say": "Your turn. Put the carrot in the bowl."},
        ], "note": "Then move the chair away from the counter. She wants to help, so give her a safe way to do it."},
        {"icon": "🧸", "when": "Another child takes her toy (or she takes theirs)", "steps": [
            {"do": "Get close and say what happened.", "say": "You had the car. Now he has it."},
            {"do": "Name her feeling.", "say": "You’re upset. You wanted the car."},
            {"do": "Offer another one, without forcing sharing.", "say": "Here’s another car. Now you both have one."},
        ], "note": "If she grabbed it, calmly give it back: “That’s his. Here’s yours.”"},
        {"icon": "📱", "when": "A video call with Daddy", "steps": [
            {"do": "Start with a big hello.", "say": "Look, it’s Daddy! Hi, Daddy!"},
            {"do": "Let her show him something.", "say": "Show Daddy your shoes!"},
            {"do": "End with a happy goodbye before she gets tired.", "say": "Bye-bye, Daddy! Blow a kiss!"},
        ], "note": "Short and happy is better than long."},
    ],
    "details": [
        {
            "icon": "🎒", "title": "Why carrying things helps her walk", "sub": "What a study found",
            "roots": ["Healthy", "Curious"],
            "lines": [
                "Researchers filmed 13-month-olds at home. Walkers often picked things up and carried them around, and they fell less often while carrying something than when their hands were empty.",
                "So a small bag or a toy in her hands on a walk outside is a good thing, not something to worry about. Just keep it light.",
                "This is one study, so it’s not proof. But it fits what parents see every day: toddlers love to carry things.",
            ],
            "refs": [REF["carry"], REF["kinedu"], REF["lovevery_carry"]],
        },
        {
            "icon": "🪜", "title": "Why chairs at the counter are a real risk", "sub": "And what to use instead",
            "roots": ["Healthy"],
            "lines": [
                "The American Academy of Pediatrics warns that a chair left next to a kitchen counter, table, or window lets a toddler climb to dangerously high places.",
                "Falls are one of the most common reasons young children get hurt at home. Chairs can tip, and toddlers can step off the edge when they turn to look at something.",
                "A learning tower has sides all around, so she can’t step off. Most are labeled for 18 months and up. Some, like the Original Convertible Learning Tower from The Learning Tower Company, are labeled for 12 months and up for a child who can stand on her own, but always check the label of the one you buy.",
                "Even with a tower, an adult stays right there, and she stays away from the stove, knives, and hot pans.",
            ],
            "refs": [REF["aap_safety"], REF["kh_falls"], REF["tower_manual"], REF["tower_age"]],
        },
    ],
    "timeline": {
        "now": 3,
        "hint": "Each step can take days or weeks. She may skip around.",
        "steps": [
            {"label": "Standing alone", "note": "Done"},
            {"label": "A few steps alone", "note": "Done"},
            {"label": "Walking more than crawling", "note": "Done indoors"},
            {"label": "Steady walker", "note": "Now: smooth indoors and carries things; outside she still wants a hand"},
            {"label": "Walks outside on her own", "note": "On grass, sand, and slopes, a little at a time"},
            {"label": "Runs (sort of) and kicks a ball", "note": "Usually around 18 to 24 months"},
        ],
        "ruler": copy.deepcopy(W11["en"]["timeline"]["ruler"]),
        "footer": "She is already walking well, which is right on time. Ask the pediatrician if she stops walking or seems to lose a skill.",
    },
    "watch": [
        "<b>Loses skills</b> she had: stops walking, pointing, waving, clapping, or turning to her name",
        "Stops pointing to ask or doesn’t look where you point",
        "By about 15 months: doesn’t look at a familiar thing when you name it, or doesn’t understand “give me” with your hand out",
        "By about 15 months: no tries at any words at all (the CDC lists one or two word tries; mention it at the checkup)",
        "After a fall: vomiting, being unusually sleepy, crying that won’t stop, or not acting like herself. Call the doctor right away.",
        "Choking: she can’t cough, cry, or breathe, or she turns blue. Call 911 and start back blows and chest thrusts.",
        "A swallowed <b>button battery or magnet</b>, even if she seems fine. Go to the ER right away.",
        "A burn from a hot pan, hot water, or the stove. Cool it under cool running water and call the doctor.",
    ],
    "sources": [
        REF["carry"], REF["outdoors"], REF["kinedu"], REF["lovevery_carry"],
        REF["aap_safety"], REF["kh_falls"], REF["tower_manual"], REF["tower_age"], REF["kitchen"], REF["naeyc_kitchen"],
        REF["parallel"], REF["aap_video"], REF["lovevery_video"], REF["aap_sibling"], REF["kh_sibling"],
        REF["serve"], REF["aap_read"], REF["ror"], REF["cdc15"], REF["pathways"], REF["lifeprint"], REF["head"],
    ],
    "talk": {
        "nav": "👨 For Daddy",
        "title": "👨 For Daddy",
        "hint": "Daddy is away some of the time. Xyla knows him on video calls now. Here is how to make calls and time at home count.",
        "intro": "<b>The big idea:</b> she knows you on the screen now. Short, happy calls where you answer what she does help her stay close to you. When you are home, ten minutes on the floor following her lead matters more than anything you buy or teach.",
        "tableHead": ["✅ Works well on a video call", "⏭️ Skip this"],
        "rows": [
            ["<b>Short calls</b>, around five to ten minutes, before she gets tired.", "Long calls while she gets fussy and wanders off."],
            ["<b>Let her show you things</b>: a toy, her shoes, a book. Name it and react: “Your shoes! Are you going outside?”", "Asking her lots of questions or asking her to say words."],
            ["<b>One song or peekaboo</b>, the same one each time, so she knows what to expect.", "Trying something new every call."],
            ["<b>Answer her</b>: smile, copy her wave, wait for her to do something back.", "Talking nonstop without pauses."],
            ["<b>Show her where you are</b> sometimes: “Daddy is in the kitchen.” It helps her understand you are somewhere else, not inside the phone.", "Calls with a TV on or other noise in the background."],
        ],
        "tableNote": "Studies of video chat with toddlers find that live calls with a warm, responsive adult work much better than recorded videos.",
        "blocks": [
            {"icon": "📱", "title": "On a video call", "lines": [
                "Mama holds the phone at her eye level, or props it up at the table during a snack.",
                "Daddy starts with a big “Hi, Xyla!” and waits for her to wave.",
                "Ask Mama to help her show you one thing. Name it and be excited.",
                "End with the same goodbye each time: “Bye-bye! Blow a kiss!”",
            ]},
            {"icon": "🏠", "title": "When Daddy is home", "lines": [
                "Ten minutes on the floor each day with your phone in another room. Follow what she does, name it, and wait for her.",
                "Take one outside walk where she leads. Hold her finger on the bumpy parts, then kneel a few steps away and let her walk to you.",
                "The bedtime book is Daddy’s. Let her turn the pages and point.",
                "Any language is fine. Speak whichever language comes most naturally to you.",
            ]},
            {"icon": "🖼️", "title": "When Daddy is away", "lines": [
                "Mama keeps a photo of Daddy where she can reach it and says: “Where is Daddy? There he is!”",
                "A recorded voice message of Daddy saying goodnight can be part of bedtime on nights he can’t call.",
            ]},
            {"icon": "👶", "title": "With the new baby", "lines": [
                "Daddy’s time with Xyla is extra special right now. When you are home, take her on a walk or read with her while Mama is with the baby.",
                "On calls, ask about her first: “Hi, big sister!”",
            ]},
        ],
        "link": {"href": "research-12-24.html", "label": "🔬 Read the full research (English): evidence ratings, stage plans, sources →"},
        "printBtn": "🖨️ Print this section",
    },
}
EN["signs"] = signs()
EN["plays"] = plays()

# ---------- checks ----------
ids = [p["id"] for p in EN["plays"]]
assert len(ids) == len(set(ids)), "duplicate play ids"
assert "one-hand-walk" not in ids and "color-match-2" not in ids
blob = json.dumps(EN, ensure_ascii=False)
for bad in ["Melody", "Wenlong", "Irvine", "Dec 4", "surroga", "小红书", "Xiaohongshu", "milk-at-one", "daycare", "family way", "Our family"]:
    assert bad not in blob, bad
import re
assert not re.search(r"[一-鿿]", blob), "Chinese characters on an English-only page"

OUT = {"id": "week-12", "emoji": "👟", "start": "2026-12-07", "end": "2026-12-13", "perLang": True, "videos": {}, "en": EN}
json.dump(OUT, open("weeks/week-12.json", "w"), ensure_ascii=False, indent=1)

html = open("week-11.html").read().replace('data-week="week-11"', 'data-week="week-12"').replace('<html lang="en">', '<html lang="en" data-site-lang="en">')
html = html.replace("Loading… 加载中…", "Loading…").replace("Please turn on JavaScript to see this page. 请打开 JavaScript 以查看此页面。", "Please turn on JavaScript to see this page.")
assert 'data-site-lang="en"' in html
open("week-12.html", "w").write(html)

W = json.load(open("weeks/weeks.json"))
W = [w for w in W if w["id"] != "week-12"]
W.append({"id": "week-12", "file": "week-12.html", "emoji": "👟", "start": "2026-12-07", "end": "2026-12-13",
          "en": {"title": "Week 12", "age": "13 months", "dates": "Dec 7 – 13, 2026",
                 "tagline": "Walking outside on her own · naming things in everyday moments · little jobs at the door and the counter · new sign: HELP"}})
json.dump(W, open("weeks/weeks.json", "w"), ensure_ascii=False, indent=1)

T = json.load(open("topics/topics.json"))
for t in T:
    if t["id"] == "research-12-24" and "week-12" not in t["weeks"]:
        t["weeks"].append("week-12")
json.dump(T, open("topics/topics.json", "w"), ensure_ascii=False, indent=1)
print("ok", len(EN["plays"]), "plays;", len(NEW), "new")
