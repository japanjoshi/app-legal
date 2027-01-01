"""Landing pages for Bloop's free printables (printables/*.html). The PDFs and preview images are built by
bloop_printables.py. Same rules as the guides: general information, no doses, patterns not causes, doctor-or-dietitian
lines, red flags in three tiers. Section html uses only <p>, <ul>, <ol>, <li>, <strong>, <a href>."""

_NHS_IBS_DIET = {"name": "NHS: IBS diet, lifestyle and medicines",
                 "url": "https://www.nhs.uk/conditions/irritable-bowel-syndrome-ibs/diet-lifestyle-and-medicines/"}
_NICE_IBS = {"name": "NICE CG61: Irritable bowel syndrome in adults: diagnosis and management", "url": "https://www.nice.org.uk/guidance/cg61"}
_NIDDK_IBS_DIET = {"name": "NIDDK: Eating, diet and nutrition for irritable bowel syndrome",
                   "url": "https://www.niddk.nih.gov/health-information/digestive-diseases/irritable-bowel-syndrome/eating-diet-nutrition"}
_NHS_IBS_SYMPTOMS = {"name": "NHS: Symptoms of irritable bowel syndrome (IBS)",
                     "url": "https://www.nhs.uk/conditions/irritable-bowel-syndrome-ibs/symptoms/"}
_LEWIS_HEATON = {"name": "Lewis SJ, Heaton KW. Stool form scale as a useful guide to intestinal transit time. Scand J "
                         "Gastroenterol. 1997;32(9):920-924. doi:10.3109/00365529709011203",
                 "url": "https://pubmed.ncbi.nlm.nih.gov/9299672/"}
_NIDDK_CONSTIPATION = {"name": "NIDDK: Definition and facts for constipation",
                       "url": "https://www.niddk.nih.gov/health-information/digestive-diseases/constipation/definition-facts"}
_NHS_CONSTIPATION = {"name": "NHS: Constipation", "url": "https://www.nhs.uk/conditions/constipation/"}
_NHS_DIARRHOEA = {"name": "NHS: Diarrhoea and vomiting", "url": "https://www.nhs.uk/conditions/diarrhoea-and-vomiting/"}
_NHS_BOWEL_CANCER = {"name": "NHS: Symptoms of bowel cancer", "url": "https://www.nhs.uk/conditions/bowel-cancer/symptoms/"}

_FLAGS = """<p><strong>See a doctor soon</strong> if a change in your bowel habits lasts more than 3 weeks, you see blood in
your poop, you've lost weight without trying, bowel cancer runs in your family, or symptoms wake you at night.</p>
<p><strong>Get seen the same day</strong> for black, sticky or tar-like poop with no food or medicine to explain it, pale
poop with yellow skin or eyes, or bloody diarrhea.</p>
<p><strong>Call 911 (US), 999 (UK), 112 (EU) or your local emergency number</strong> for heavy bleeding, sudden severe belly
pain, vomiting blood, or feeling faint or confused.</p>
<p>Don't wait to fill in a diary if any of these happen. Our guide to <a href="../guides/when-to-see-a-doctor-about-poop.html">when
to see a doctor about poop</a> has the full list.</p>"""

PRINTABLES = [
    {
        "slug": "food-and-symptom-diary",
        "title": "Free Food and Symptom Diary (PDF): Printable IBS Food Diary",
        "description": "A free printable food and symptom diary for IBS and gut symptoms: a week of daily pages for food, "
                       "symptoms, poop type, sleep and stress. US Letter and A4 PDF, no email needed.",
        "h1": "Free food and symptom diary (printable PDF)",
        "short": "A week of daily pages: food, symptoms, poop, sleep and stress",
        "card": "Food and symptom diary",
        "answer": "A food and symptom diary is a simple record of what you eat and drink, and how your gut feels after. "
                  "This free printable has seven daily pages, one for each day of a week, with room for meals, "
                  "symptoms, poop type, sleep, stress and medicines. Keep it for two weeks or more, then take it to "
                  "your doctor or a dietitian.",
        "pages": "7 pages, one per day",
        "sections": [
            {"h2": "What's on each page", "html": """<ul>
<li><strong>Food and drink,</strong> with the time and roughly how much. Eleven rows a day.</li>
<li><strong>Symptoms after, and when,</strong> using a short key: bloating, pain, gas, urgency, heartburn, nausea and
tiredness, each rated 1 to 3.</li>
<li><strong>Your poop,</strong> as a Bristol type from 1 to 7.</li>
<li><strong>The rest of your day:</strong> sleep, stress, water, medicines, supplements and your period, plus one
line for anything unusual, like travel or a late meal.</li>
</ul>"""},
            {"h2": "How to use it", "html": """<ol>
<li><strong>Write things down as you go,</strong> not at the end of the day. Memory is kind to some foods and unfair to
others.</li>
<li><strong>Note symptoms with a time,</strong> such as "Bl2, 1 h after". Some reactions take hours, so the time helps
when you look back.</li>
<li><strong>Keep going on good days.</strong> The days when nothing happens are what make a pattern stand out.</li>
<li><strong>Keep it for at least two weeks.</strong> One bad day after a meal is not a pattern. The same symptom after
the same food, again and again, might be.</li>
<li><strong>Look for patterns, not proof.</strong> A diary shows what tends to go together. It can't tell you what
causes what.</li>
</ol>
<p>The NHS suggests keeping a diary of what you eat and any symptoms if you have IBS, to help work out what makes them
worse.</p>"""},
            {"h2": "Take it to your doctor or a dietitian", "html": """<p>A diary is most useful in front of someone who
can read it with you. A doctor can check whether something other than IBS could explain your symptoms. A dietitian
can help you test a suspect food safely.</p>
<p><strong>Check with your doctor or a dietitian before cutting out whole foods or food groups.</strong> Cutting out
a lot at once can make it harder to eat well and harder to tell what really helped. UK guidelines (NICE) suggest
trying diets such as low-FODMAP only with a dietitian or other health professional trained in them.</p>
<p>Our <a href="../guides/ibs-food-diary.html">IBS food diary guide</a> explains common triggers and how diaries are
used.</p>"""},
            {"h2": "When not to wait", "html": _FLAGS},
        ],
        "cta": "Bloop's daily check-in records meals, food tags, water, sleep and stress in ten seconds, next to each "
               "log. Insights then shows what your better and worse days tend to line up with.",
        "cta_shot": "04-check-in",
        "cta_alt": "Bloop's daily check-in: four glasses of water, sleep, food tags and two meals noted.",
        "faqs": [
            {"q": "Is this food diary really free?",
             "a": "Yes. Download the PDF and print as many copies as you like. There's no email or sign-up."},
            {"q": "How long should I keep a food and symptom diary?",
             "a": "At least two weeks is a good start, because one bad day is not a pattern. Your doctor or dietitian may "
                  "ask you to keep it for longer."},
            {"q": "What should I write in a food diary for IBS?",
             "a": "What you ate and drank, when, and roughly how much; any symptoms and when they started; your poop "
                  "type; and things like sleep, stress, medicines and your period, which can also affect your gut."},
            {"q": "Can a food diary tell me which foods cause my symptoms?",
             "a": "Not on its own. It shows what tends to go together, which is a good starting point for a doctor or "
                  "dietitian. Check with them before cutting out whole foods or food groups."},
            {"q": "Which paper size should I print?",
             "a": "US Letter for the US and Canada, A4 for most other countries. Both PDFs have the same seven pages."},
        ],
        "sources": [_NHS_IBS_DIET, _NICE_IBS, _NIDDK_IBS_DIET, _NHS_IBS_SYMPTOMS],
    },
    {
        "slug": "bowel-movement-log",
        "title": "Printable Bowel Movement Log (Free PDF): Stool Diary Template",
        "description": "A free printable bowel movement log and stool diary: two weeks on one page, with a Bristol stool "
                       "chart key, flags and notes. US Letter and A4 PDF, no email needed.",
        "h1": "Printable bowel movement log (free PDF)",
        "short": "Two weeks on one page, with a Bristol stool chart key",
        "card": "Bowel movement log",
        "answer": "A bowel movement log, or stool diary, records when you poop and what it looks like. This free "
                  "printable fits two weeks on one page: one row per day, with room for three visits, their Bristol "
                  "type, flags for blood, pain, straining and urgency, and notes. A Bristol chart key is printed at "
                  "the top.",
        "pages": "1 page, two weeks",
        "sections": [
            {"h2": "What's on the page", "html": """<ul>
<li><strong>A Bristol stool chart key</strong> across the top, types 1 to 7, so you can pick a number at a glance.</li>
<li><strong>Fourteen rows,</strong> one per day, each with space for the time and type of up to three poops.</li>
<li><strong>Four tick boxes per day</strong> for blood, pain, straining and urgency.</li>
<li><strong>A notes column</strong> for color, food, medicines and stress.</li>
</ul>"""},
            {"h2": "How to use it", "html": """<ol>
<li><strong>Write it down each time,</strong> with the time and the Bristol type. A number means the same thing to you
and your doctor.</li>
<li><strong>Write "none" on days you don't go.</strong> Those days matter as much as the others.</li>
<li><strong>Tick a flag when it happens,</strong> even if it seems small.</li>
<li><strong>After two weeks, look at your usual.</strong> How often do you go, and which types do you see most? Only you
know what's normal for you, so a change from your own usual matters more than a textbook number.</li>
</ol>
<p>Types 3 and 4 are the easiest to pass. Types 1 and 2 often go with constipation, and 6 and 7 with diarrhea. See our
<a href="../guides/bristol-stool-chart.html">Bristol stool chart guide</a> for each type, with a printable chart.</p>"""},
            {"h2": "Why doctors find a log useful", "html": """<p>When you see a doctor about your bowels, they'll ask how
often you go, what it looks like, and since when. A log turns "I think it's been a few weeks" into dates and numbers.
Our guide to <a href="../guides/gastroenterologist-appointment.html">preparing for a gastroenterologist appointment</a>
covers what else to bring.</p>"""},
            {"h2": "When not to wait", "html": _FLAGS},
        ],
        "cta": "Bloop logs a poop in one tap, learns your usual gap and type, and turns weeks of logs into a PDF your "
               "doctor can read in a minute.",
        "cta_shot": "02-your-normal",
        "cta_alt": "Your normal in Bloop: you usually go about once a day, mostly in the morning, mostly type 4.",
        "faqs": [
            {"q": "Is this bowel movement log free?",
             "a": "Yes. Download the PDF and print as many copies as you like. There's no email or sign-up."},
            {"q": "What's the difference between a bowel diary, a stool diary and a poop log?",
             "a": "Nothing much: they're different names for the same record of when you poop and what it looks like."},
            {"q": "How long should I keep a bowel movement log?",
             "a": "Two weeks, one page, is a good start and shows your usual. If your doctor asks for a log, keep it for "
                  "as long as they suggest."},
            {"q": "What if I go more than three times a day?",
             "a": "Use the notes column, or write the extra visits in the margin. If you're going much more often than "
                  "usual, or have diarrhea for more than a week, see a doctor."},
            {"q": "Which paper size should I print?",
             "a": "US Letter for the US and Canada, A4 for most other countries."},
        ],
        "sources": [_LEWIS_HEATON, _NIDDK_CONSTIPATION, _NHS_CONSTIPATION, _NHS_DIARRHOEA, _NHS_BOWEL_CANCER],
    },
]
