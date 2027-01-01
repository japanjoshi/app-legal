"""Article content for Bloop's SEO guide pages.

One dict per page in GUIDES. Facts come from the sources listed on each page (NHS, NICE, NIDDK, MedlinePlus, Cleveland
Clinic, society guidelines and trials). Section html uses only <p>, <ul>, <ol>, <li>, <strong>, <em>, <a href>, and
table tags. Optional section "id" keeps an old anchor when a heading changes; optional "card_at" places the app card
before that section. Medical and safety fixes from the 1 Jan 2027 audit: red flags in three tiers (see a doctor soon,
same day, emergency), no doses, doctor-or-dietitian lines. General information, not medical advice; not reviewed by
a clinician.
"""

GUIDES = [
    {
        'slug': 'bristol-stool-chart',
        'title': 'Bristol Stool Chart: The 7 Types of Poop Explained',
        'description': 'The Bristol stool chart sorts poop into 7 types, from hard lumps to watery. See what each type means, which ones are healthy, and when to talk to a doctor.',
        'h1': 'The Bristol stool chart: what your poop type says',
        'short': 'Seven types of poop, and what each one says about your gut',
        'minutes': 7,
        'answer': 'The Bristol stool chart (or Bristol stool scale) sorts poop into seven types by shape and texture, from type 1 (separate hard lumps) to type 7 (watery, no solid pieces). Types 3 and 4 are the easiest to pass and are seen as the healthy middle. Types 1 and 2 point toward constipation, and types 5 to 7 toward diarrhea.',
        "sections": [
            {
                "h2": 'What the Bristol stool chart is',
                "html": """<p>The Bristol stool chart is a simple picture scale that doctors use to describe poop. It was developed by Ken Heaton and colleagues in Bristol, England, and validated in 1997 by Stephen Lewis and Kenneth Heaton. It is now used by gastroenterologists, family doctors and nurses around the world.</p>
<p>The reason it caught on is simple. Words like "normal," "loose" or "a bit hard" mean different things to different people. A number does not. If you tell a doctor you have mostly had type 2 for a month, they know exactly what you mean.</p>
<p>The chart has seven types. Lower numbers are harder and drier. Higher numbers are softer and wetter. You do not need to measure anything. You just look, and pick the picture that matches best.</p>""",
            },
            {
                "h2": 'The 7 types at a glance',
                "html": """{{bristol_chart}}
{{bristol_printable}}""",
            },
            {
                "h2": 'Each type, and what it suggests',
                "html": """<table>
<thead><tr><th>Type</th><th>Looks like</th><th>What it suggests</th></tr></thead>
<tbody>
<tr><td>Type 1</td><td>Separate hard lumps, like nuts or pebbles. Hard to pass.</td><td>Often goes with constipation. Poop has spent a long time in the bowel.</td></tr>
<tr><td>Type 2</td><td>Sausage-shaped but lumpy and firm.</td><td>Often goes with constipation, usually a little milder than type 1.</td></tr>
<tr><td>Type 3</td><td>Sausage-shaped with cracks on the surface.</td><td>The healthy range. Easy to pass.</td></tr>
<tr><td>Type 4</td><td>Smooth and soft, like a sausage or snake.</td><td>The healthy range. Easy to pass.</td></tr>
<tr><td>Type 5</td><td>Soft blobs with clear-cut edges. Passes easily.</td><td>On the soft side. Common now and then. Many in a row lean toward diarrhea.</td></tr>
<tr><td>Type 6</td><td>Fluffy, mushy pieces with ragged edges.</td><td>Often goes with diarrhea. Poop is moving through quickly.</td></tr>
<tr><td>Type 7</td><td>Watery, with no solid pieces. Entirely liquid.</td><td>Often goes with diarrhea. Keep drinking fluids, and watch how long it lasts.</td></tr>
</tbody>
</table>""",
            },
            {
                "h2": 'Types 1 and 2: hard and slow',
                "html": """<p>Types 1 and 2 are hard because they have spent a long time in the large bowel. One of the bowel's jobs is to take water back from what passes through it. The longer poop sits there, the more water is drawn out, and the drier and lumpier it gets.</p>
<p>These types are usually harder to pass. You might strain, feel like you have not fully emptied, or go less often than usual. They often go along with constipation, which is very common and usually short-lived.</p>
<p>Common reasons include not enough fiber or fluid, sitting still for long stretches, ignoring the urge to go, a change in routine such as travel, some medicines, and stress. If you are seeing a lot of types 1 and 2, our guide to <a href="constipation-relief.html">constipation relief</a> covers what tends to help.</p>""",
            },
            {
                "h2": 'Types 3 and 4: the ones to aim for',
                "html": """<p>Types 3 and 4 are soft enough to pass without straining but formed enough to hold together. They are common types, and they are what doctors usually think of as the healthy middle of the scale.</p>
<p>You do not need a perfect type 4 every time. Bodies vary from day to day with food, sleep, exercise and stress. The occasional harder or softer one is normal. What matters more is your usual pattern and whether it changes.</p>""",
            },
            {
                "h2": 'Types 5 to 7: soft to watery',
                "html": """<p>As you move up the scale, poop gets softer because it is moving through the bowel faster and less water is taken back out.</p>
<ul>
<li><strong>Type 5</strong> is soft blobs with clear edges. A type 5 now and then is common, especially after a big or rich meal.</li>
<li><strong>Type 6</strong> is mushy and fluffy with ragged edges. Several in a day count as diarrhea.</li>
<li><strong>Type 7</strong> is liquid with no solid pieces. This is diarrhea, and the main thing to watch is fluid loss.</li>
</ul>
<p>Most diarrhea in adults clears up on its own within a week. If you are having lots of 6s and 7s, see our guide on <a href="diarrhea-what-to-do.html">what to do about diarrhea</a> for how to stay hydrated and when to get help.</p>""",
            },
            {
                "h2": 'Why the shape of your poop says more than you might think',
                "html": """<p>The chart is not just about looks. In their 1997 validation study, Lewis and Heaton measured how long it took food to travel through the gut in 66 volunteers, using small markers that show up on an X-ray. They found that stool form matched that transit time more closely than how often people went to the bathroom, or how much they passed.</p>
<p>When volunteers took a medicine that speeds the gut up, their poop moved up the scale. When they took one that slows it down, it moved down. That is why doctors still use the chart today: the type is a quick, no-equipment window into how fast things are moving inside.</p>
<p>It is also why a single type means little on its own. One reading is a moment. A few weeks of readings show a pattern, and the pattern is what a doctor can use.</p>""",
            },
            {
                "h2": 'How to use the chart at home',
                "html": """<p>You can use the Bristol scale yourself to keep an eye on your own gut. A few tips make it more useful:</p>
<ul>
<li><strong>Note the type each time, not just the bad days.</strong> The normal days are what make a change stand out.</li>
<li><strong>Write down color too.</strong> Shape and color together tell a fuller story. Our <a href="poop-color-chart.html">poop color chart</a> explains what different colors usually mean.</li>
<li><strong>Add context.</strong> Food, water, sleep, stress and new medicines can all shift your type. A note beside each entry saves you guessing later.</li>
<li><strong>Look at weeks, not days.</strong> Ask yourself whether your usual type has moved, and for how long.</li>
</ul>
<p>Bloop makes this quick. You log a visit with one tap, and you can add the Bristol type, color and notes if you want to. Over time, Insights shows which types you see most, and the doctor report PDF puts your types, colors and frequency on one page you can bring to an appointment.</p>""",
            },
            {
                "h2": 'When to see a doctor',
                "html": """<p>Most changes in poop come from food, stress, travel or a stomach bug, and settle on their own. These are the signs worth acting on.</p>
<p><strong>See a doctor soon (make an appointment) if:</strong></p>
<ul>
<li>a change in your bowel habits (looser, harder, more often or less often) lasts more than 3 weeks</li>
<li>you see blood in your poop or on the toilet paper</li>
<li>you've lost weight without trying, or feel unusually tired or short of breath (possible signs of anemia)</li>
<li>belly pain or bloating keeps coming back, or you can feel a lump in your belly</li>
<li>bowel cancer runs in your family, or you're over 50 and your bowel habits have changed</li>
<li>your symptoms wake you up at night</li>
<li>diarrhea (types 6 and 7) lasts more than about a week, or keeps coming back</li>
<li>hard poop (types 1 and 2) doesn't improve with more fiber, fluid and movement</li>
</ul>
<p>Don't wait 3 weeks for blood, weight loss, a lump or pain that won't go away.</p>
<p><strong>Get seen the same day (an urgent appointment, urgent care, or an advice line such as NHS 111) if:</strong></p>
<ul>
<li>your poop is black and sticky or tar-like, or dark red, and no food or medicine explains it. Iron tablets and bismuth (Pepto-Bismol) can darken poop, but they don't usually make it sticky or tarry. If you take iron and your poop is tarry, or you feel dizzy or faint, get same-day advice.</li>
<li>your poop is pale or clay-colored and your skin or the whites of your eyes look yellow, or your pee is dark</li>
<li>you have bloody diarrhea</li>
<li>constipation comes with a fever, vomiting or lower back pain, or you can't pass gas</li>
<li>you have diarrhea with signs of dehydration, such as peeing very little and feeling dizzy</li>
</ul>
<p><strong>Call 911 (US), 999 (UK), 112 (EU) or your local emergency number if:</strong></p>
<ul>
<li>you're passing a lot of blood or clots, or the bleeding won't stop</li>
<li>you have sudden, severe belly pain</li>
<li>you're vomiting blood, or something that looks like coffee grounds</li>
<li>you feel faint, confused or very drowsy</li>
</ul>
<p>For adults. For babies and children, or if you're pregnant, ask your doctor or midwife.</p>
<p>Our guide to <a href="when-to-see-a-doctor-about-poop.html">when to see a doctor about poop</a> lists the warning signs in full.</p>""",
            },
        ],
        "faqs": [
            {"q": 'What is a healthy poop on the Bristol stool chart?', "a": 'Types 3 and 4 are seen as the healthy middle. They are sausage-shaped, either with a few cracks or smooth and soft, and they pass easily without straining.'},
            {"q": 'Is type 5 poop normal?', "a": 'A type 5 now and then is common, especially after a rich meal. If most of your poop is type 5 or softer for weeks, mention it to a doctor.'},
            {"q": 'What does type 1 poop mean?', "a": 'Type 1 is separate hard lumps. It usually means poop has spent a long time in the bowel and is a common sign of constipation. More fiber, fluid and movement often help, and a doctor or dietitian can help if it keeps happening.'},
            {"q": 'What does type 6 or 7 poop mean?', "a": 'Types 6 and 7 are mushy to watery and usually mean diarrhea. Keep drinking fluids, and see a doctor if it lasts more than about a week. Get seen the same day if there is blood in it or you have signs of dehydration, and get emergency help for sudden, severe belly pain.'},
            {"q": 'Why is it called the Bristol stool chart?', "a": 'It was developed by Ken Heaton and colleagues in Bristol, England, and validated in 1997 by Lewis and Heaton. It is also called the Bristol stool scale or Bristol stool form scale.'},
            {"q": 'Is it normal for my poop type to change from day to day?', "a": 'Yes. Food, fluids, sleep, exercise and stress all shift it a little. A change that lasts three weeks or more is the kind worth talking to a doctor about.'},
        ],
        "sources": [
            {"name": "O'Donnell LJ, Virjee J, Heaton KW. Detection of pseudodiarrhoea by simple clinical assessment of intestinal transit rate. BMJ. 1990;300:439-440. doi:10.1136/bmj.300.6722.439", "url": 'https://doi.org/10.1136/bmj.300.6722.439'},
            {"name": 'Lewis SJ, Heaton KW. Stool form scale as a useful guide to intestinal transit time. Scand J Gastroenterol. 1997;32(9):920-924. doi:10.3109/00365529709011203', "url": 'https://pubmed.ncbi.nlm.nih.gov/9299672/'},
            {"name": 'Cleveland Clinic: Bristol Stool Chart', "url": 'https://my.clevelandclinic.org/health/diagnostics/bristol-stool-chart'},
            {"name": 'NHS: Constipation', "url": 'https://www.nhs.uk/conditions/constipation/'},
            {"name": 'NHS: Diarrhoea and vomiting', "url": 'https://www.nhs.uk/conditions/diarrhoea-and-vomiting/'},
            {"name": 'NHS: Bleeding from the bottom (rectal bleeding)', "url": 'https://www.nhs.uk/conditions/bleeding-from-the-bottom-rectal-bleeding/'},
        ],
        "related": ['poop-color-chart', 'how-often-should-you-poop', 'constipation-relief'],
    },
    {
        'slug': 'how-often-should-you-poop',
        'title': "How Often Should You Poop? What's Normal and When to Worry",
        'description': 'How often should you poop? Anywhere from three times a day to three times a week can be normal. Learn what counts, what changes it, and when to worry.',
        'h1': 'How often should you poop?',
        'short': "Three a day or three a week can both be normal. Here's why",
        'minutes': 5,
        'answer': 'For most adults, anywhere from three times a day to three times a week is normal. There is no single right number. What matters most is your own usual pattern, and whether it changes and stays changed.',
        "sections": [
            {
                "h2": 'The normal range is wider than you think',
                "html": """<p>Many people assume that a healthy gut means one bowel movement a day. In reality, the range is much wider. Research suggests that a typical, healthy frequency runs from about three times a day to three times a week.</p>
<p>So if you go twice a day, that can be normal. If you go every other day, that can be normal too. Someone who goes every second day is not constipated just because a friend goes every morning.</p>
<p>Your own pattern tends to stay fairly steady over time. That steadiness is what makes it useful. Once you know your usual, a real change is easy to spot.</p>""",
            },
            {
                "h2": 'Why your usual matters more than a number',
                "html": """<p>Doctors care less about a fixed number and more about what is normal for you. The US National Institute of Diabetes and Digestive and Kidney Diseases (NIDDK) puts it plainly: people have different bowel patterns, and only you know what is normal for you.</p>
<p>That means the useful questions are:</p>
<ul>
<li>How often do I usually go?</li>
<li>What does it usually look like?</li>
<li>Has that changed, and for how long?</li>
</ul>
<p>The look of your poop matters as much as the timing. Soft, formed poop that passes easily (types 3 and 4 on the <a href="bristol-stool-chart.html">Bristol stool chart</a>) is a good sign, whether you go daily or every other day.</p>""",
            },
            {
                "h2": 'When going less often counts as constipation',
                "html": """<p>Going fewer than three times a week is one of the signs doctors use for constipation, along with hard, dry or lumpy poop that is difficult or painful to pass. The NHS suggests you are likely constipated if you have not pooped at least three times in the last week, or if your poop is hard and you are straining.</p>
<p>Constipation is common. NIDDK estimates that about 16 in 100 US adults have symptoms, rising to about 33 in 100 adults aged 60 and over. It is usually short-lived and gets better with simple changes. Our guide to <a href="constipation-relief.html">constipation relief</a> covers what helps.</p>""",
            },
            {
                "h2": 'When going more often counts as diarrhea',
                "html": """<p>Going more often is only a concern if the poop is loose or watery. NIDDK defines diarrhea as loose, watery poop three or more times a day, or more often than is normal for you.</p>
<p>Three soft, formed bowel movements a day can be perfectly normal. Three watery ones are diarrhea. Short bouts usually clear up within a week. See <a href="diarrhea-what-to-do.html">diarrhea: what to do</a> for how to manage it.</p>""",
            },
            {
                "h2": 'What changes how often you go',
                "html": """<p>Your bathroom rhythm is shaped by many everyday things:</p>
<ul>
<li><strong>Fiber.</strong> Fruit, vegetables, whole grains, beans and oats add bulk and help poop move. Most adults eat less fiber than health guidelines suggest. If you want to eat more, add it slowly, and if you have a health condition, are pregnant, or have IBS, check with your doctor or a dietitian before making big changes to what you eat.</li>
<li><strong>Fluids.</strong> Drinking enough helps fiber do its job and keeps poop soft.</li>
<li><strong>Movement.</strong> Regular activity, even a daily walk, helps keep things moving.</li>
<li><strong>Meals.</strong> Eating triggers the gastrocolic reflex, a signal from the stomach to the colon to make room. It is one reason many people go after meals, often breakfast.</li>
<li><strong>Routine and travel.</strong> Changes in sleep, meal times and surroundings can slow things down.</li>
<li><strong>Stress.</strong> The gut and brain are closely linked, so stress can speed things up or slow them down.</li>
<li><strong>Medicines.</strong> Some medicines, such as opioid painkillers, often cause constipation. Others, including antibiotics, can cause looser poop.</li>
</ul>""",
            },
            {
                "h2": 'How to find your own normal',
                "html": """<p>Most people do not actually know their own pattern. Memory is unreliable, especially for something we try not to think about. A simple log for a couple of weeks gives you a clear answer.</p>
<p>Note each visit, and if you like, add the type and anything unusual. Days with no bowel movement are worth noticing too, since they are part of the pattern.</p>
<p>Bloop does the math for you. After a handful of one-tap logs, it learns your usual gap between visits, and the Today screen shows each day against it. That way you can tell the difference between a normal quiet day and a real change, without counting on your fingers.</p>
<p>To do it on paper, print our free <a href="../printables/bowel-movement-log.html">bowel movement log</a>: two weeks on one page.</p>""",
            },
            {
                "h2": 'When to see a doctor',
                "html": """<p>A change from your usual is the signal to pay attention to, not the number itself. These are the signs worth acting on.</p>
<p><strong>See a doctor soon (make an appointment) if:</strong></p>
<ul>
<li>a change in your bowel habits (looser, harder, more often or less often) lasts more than 3 weeks</li>
<li>you see blood in your poop or on the toilet paper</li>
<li>you've lost weight without trying, or feel unusually tired or short of breath (possible signs of anemia)</li>
<li>belly pain or bloating keeps coming back, or you can feel a lump in your belly</li>
<li>bowel cancer runs in your family, or you're over 50 and your bowel habits have changed</li>
<li>your symptoms wake you up at night</li>
<li>your poop is softer, thinner or looser than normal for 3 weeks</li>
<li>constipation doesn't improve with self-care, or keeps coming back</li>
</ul>
<p>Don't wait 3 weeks for blood, weight loss, a lump or pain that won't go away.</p>
<p><strong>Get seen the same day (an urgent appointment, urgent care, or an advice line such as NHS 111) if:</strong></p>
<ul>
<li>your poop is black and sticky or tar-like, or dark red, and no food or medicine explains it. Iron tablets and bismuth (Pepto-Bismol) can darken poop, but they don't usually make it sticky or tarry. If you take iron and your poop is tarry, or you feel dizzy or faint, get same-day advice.</li>
<li>your poop is pale or clay-colored and your skin or the whites of your eyes look yellow, or your pee is dark</li>
<li>you have bloody diarrhea</li>
<li>constipation comes with a fever, vomiting or lower back pain, or you can't pass gas</li>
<li>you have diarrhea with signs of dehydration, such as peeing very little and feeling dizzy</li>
</ul>
<p><strong>Call 911 (US), 999 (UK), 112 (EU) or your local emergency number if:</strong></p>
<ul>
<li>you're passing a lot of blood or clots, or the bleeding won't stop</li>
<li>you have sudden, severe belly pain</li>
<li>you're vomiting blood, or something that looks like coffee grounds</li>
<li>you feel faint, confused or very drowsy</li>
</ul>
<p>For adults. For babies and children, or if you're pregnant, ask your doctor or midwife.</p>
<p>Our guide to <a href="when-to-see-a-doctor-about-poop.html">when to see a doctor about poop</a> has the full list.</p>""",
            },
        ],
        "faqs": [
            {"q": 'Is it normal to not poop every day?', "a": 'Yes. Going as little as three times a week can be normal for some adults, as long as your poop is soft and easy to pass and your pattern has not changed.'},
            {"q": 'How many days without pooping is too long?', "a": 'Fewer than three bowel movements a week is one sign of constipation. If you are going much less often than your usual, or it is hard and painful to go, try more fiber, fluid and movement, and see a doctor if it does not improve.'},
            {"q": 'Is pooping three times a day normal?', "a": 'It can be. Up to three times a day is within the normal range if the poop is formed. Three or more loose, watery stools a day counts as diarrhea.'},
            {"q": 'Why do I always poop after eating?', "a": 'Eating triggers the gastrocolic reflex, a signal from your stomach that tells your colon to move things along. It is normal and is one reason many people go after meals, often breakfast.'},
            {"q": 'When should I worry about a change in bowel habits?', "a": 'Talk to a doctor if a change in how often you go, or how your poop looks, lasts three weeks or more. Do not wait three weeks for blood, weight loss, a lump or pain that will not go away. Black, tarry poop needs same-day advice.'},
        ],
        "sources": [
            {"name": 'Cleveland Clinic: Frequent bowel movements', "url": 'https://my.clevelandclinic.org/health/symptoms/17791-frequent-bowel-movements'},
            {"name": 'NIDDK: Definition and facts for constipation', "url": 'https://www.niddk.nih.gov/health-information/digestive-diseases/constipation/definition-facts'},
            {"name": 'NIDDK: Definition and facts for diarrhea', "url": 'https://www.niddk.nih.gov/health-information/digestive-diseases/diarrhea/definition-facts'},
            {"name": 'NHS: Constipation', "url": 'https://www.nhs.uk/conditions/constipation/'},
            {"name": 'NHS: Bleeding from the bottom (rectal bleeding)', "url": 'https://www.nhs.uk/conditions/bleeding-from-the-bottom-rectal-bleeding/'},
            {"name": 'Cleveland Clinic: Gastrocolic reflex', "url": 'https://my.clevelandclinic.org/health/body/gastrocolic-reflex'},
        ],
        "related": ['bristol-stool-chart', 'constipation-relief', 'when-to-see-a-doctor-about-poop'],
    },
    {
        'slug': 'poop-color-chart',
        'title': 'Poop Color Chart: What Your Stool Color Means',
        'description': 'A poop color chart for adults: what brown, green, yellow, black, red and pale stool color means, which causes are harmless, and when to call a doctor.',
        'h1': 'Poop color chart: what each stool color means',
        'short': 'Green, yellow, black, red or pale: food, or a sign to check?',
        'minutes': 7,
        'answer': 'Any shade of brown is normal; the color comes from bile. Green, yellow and red are often down to food, but black, tar-like poop, red blood, or very pale, clay-colored poop can be signs of a problem and are worth telling a doctor about. Black, tarry poop with no food or medicine to explain it needs same-day advice.',
        "sections": [
            {
                "h2": 'Why poop is brown',
                "html": """<p>Brown, in any shade from light tan to dark chocolate, is the normal color for adult poop. The color comes mostly from bile, a fluid your liver makes to help digest fat. A pigment in bile is changed by gut bacteria into the brown that colors poop, and the exact shade shifts as food moves through your gut.</p>
<p>Because of that, poop color is a mix of what you ate, how fast it moved through, and how much bile reached it. Most color changes come from food or drink and fade within a day or two once that food has passed. A color that sticks around, or comes with other symptoms, is the kind worth checking.</p>""",
            },
            {
                "h2": 'Stool colors at a glance',
                "html": """{{color_chart}}""",
            },
            {
                "h2": 'Poop color chart: causes and when to see a doctor',
                "html": """<table>
<thead><tr><th>Color</th><th>Common causes</th><th>When to see a doctor</th></tr></thead>
<tbody>
<tr><td>Brown (any shade)</td><td>Normal. Comes from bile.</td><td>No need, unless the shape or frequency changes for weeks.</td></tr>
<tr><td>Green</td><td>Leafy greens like spinach or kale, green food coloring, or food moving through quickly, as in diarrhea.</td><td>If it lasts more than a few days with no food reason, or comes with diarrhea, fever or pain.</td></tr>
<tr><td>Yellow</td><td>Carrots, sweet potatoes or fatty food. Yellow, greasy, very smelly poop that is hard to flush can mean fat is not being absorbed.</td><td>If yellow, greasy poop keeps happening.</td></tr>
<tr><td>Black</td><td>Iron tablets, bismuth medicines (such as Pepto-Bismol), activated charcoal, black licorice, blueberries.</td><td>Black, sticky, tar-like poop with no such reason can mean bleeding higher up in the gut. Get seen the same day.</td></tr>
<tr><td>Red</td><td>Beets, red food coloring, cranberries, tomato juice or soup.</td><td>Blood on or in your poop is always worth telling a doctor about. Dark red poop needs same-day advice, and heavy bleeding needs emergency care.</td></tr>
<tr><td>Pale, white or clay</td><td>Can mean bile is not reaching the gut. Some anti-diarrhea medicines can also lighten it.</td><td>Get seen the same day if your skin or the whites of your eyes look yellow, or your pee is dark. Otherwise, tell a doctor if it lasts more than a day or two.</td></tr>
</tbody>
</table>""",
            },
            {
                "h2": 'Green poop',
                "html": """<p>Green poop is very common and is usually harmless. The usual reasons are:</p>
<ul>
<li><strong>Green food.</strong> Spinach, kale and other leafy greens.</li>
<li><strong>Food coloring.</strong> Green, blue or purple dyes in drinks, frosting or candy.</li>
<li><strong>Fast transit.</strong> When food moves through your gut quickly, as it does with diarrhea, poop can come out green instead of brown.</li>
</ul>
<p>Green that lasts more than a few days with no food to explain it, or that comes with ongoing diarrhea, is worth mentioning to a doctor.</p>""",
            },
            {
                "h2": 'Yellow poop',
                "html": """<p>Yellow or orange tints often come from foods such as carrots and sweet potatoes, or from a fatty meal.</p>
<p>The pattern to watch for is different: poop that is yellow, greasy, smells very bad and is hard to flush. That can mean fat is not being absorbed properly. Conditions such as celiac disease or problems with the pancreas can cause it. If this keeps happening, tell a doctor.</p>""",
            },
            {
                "h2": 'Black poop',
                "html": """<p>Black poop has a few harmless causes:</p>
<ul>
<li>Iron tablets.</li>
<li>Bismuth medicines, such as Pepto-Bismol.</li>
<li>Activated charcoal.</li>
<li>Black licorice or blueberries.</li>
</ul>
<p>Iron tablets and bismuth can darken poop, but they don't usually make it sticky or tarry. Without one of those reasons, black, sticky, tar-like poop can be a sign of bleeding higher up in the gut, such as the stomach. Blood turns dark as it is digested on the way through. Get seen the same day: ask for an urgent appointment, go to urgent care, or call an advice line such as NHS 111. If you take iron and your poop is tarry, get same-day advice too.</p>
<p>Call 911 (US), 999 (UK), 112 (EU) or your local emergency number if you are vomiting blood or something that looks like coffee grounds, or you feel faint, confused or very drowsy.</p>""",
            },
            {
                "h2": 'Red poop',
                "html": """<p>Red can come from food: beets, cranberries, tomato juice or soup, and red food coloring can all tint poop red.</p>
<p>Red can also mean blood. Bright red blood usually comes from low down in the bowel or the bottom, often from hemorrhoids (piles) or a small tear called an anal fissure. These are common and not usually serious, but blood in your poop is always worth telling a doctor about, because it can sometimes be a sign of something that needs treatment, including bowel cancer.</p>
<p>Dark red poop needs same-day advice. Call 911 (US), 999 (UK), 112 (EU) or your local emergency number if bleeding does not stop, or if there is a lot of blood or large clots.</p>""",
            },
            {
                "h2": 'Pale, white or clay-colored poop',
                "html": """<p>Very pale, white, gray or clay-colored poop can mean bile is not reaching your gut. That can happen with liver problems, a blocked bile duct, gallstones or problems with the pancreas. Some anti-diarrhea medicines can also make poop lighter.</p>
<p>If your poop is pale and your skin or the whites of your eyes look yellow (jaundice), or your pee is dark, get seen the same day. Otherwise, tell a doctor if pale poop lasts more than a day or two, or comes with tummy pain.</p>""",
            },
            {
                "h2": 'How long a color change should last',
                "html": """<p>A food-related color change is short. Once the beets, spinach or blue frosting has passed through, your poop should go back to brown, usually within a day or two. Cleveland Clinic advises contacting a doctor if your poop stays a color other than brown for more than a few days, or if its color keeps changing.</p>
<p>Medicines are the other common cause. Iron tablets and bismuth medicines can keep poop dark for as long as you take them, and some anti-diarrhea medicines can make it lighter. If a new medicine lines up with a color change, mention it to your doctor or pharmacist, but do not stop a prescribed medicine on your own.</p>
<p>Color is also only part of the picture. A normal brown poop can still be a concern if it is suddenly much harder, looser or thinner than usual for weeks. The <a href="bristol-stool-chart.html">Bristol stool chart</a> helps you describe shape, and <a href="how-often-should-you-poop.html">how often you go</a> matters too.</p>""",
            },
            {
                "h2": 'Keep track of the color',
                "html": """<p>Colors are easy to forget, and "it was a bit dark on Tuesday" is hard for a doctor to work with. If something looks unusual, note the color, the date and anything you ate or took that might explain it, such as beets, iron tablets or a new medicine.</p>
<p>In Bloop, color is an optional tap on any log, alongside the <a href="bristol-stool-chart.html">Bristol type</a> and a blood flag. It shows up in your history and in the doctor report PDF, so you do not have to remember it later.</p>""",
            },
            {
                "h2": 'When to see a doctor',
                "html": """<p>Most color changes come from food and fade within a day or two. These are the signs worth acting on.</p>
<p><strong>See a doctor soon (make an appointment) if:</strong></p>
<ul>
<li>a change in your bowel habits (looser, harder, more often or less often) lasts more than 3 weeks</li>
<li>you see blood in your poop or on the toilet paper</li>
<li>you've lost weight without trying, or feel unusually tired or short of breath (possible signs of anemia)</li>
<li>belly pain or bloating keeps coming back, or you can feel a lump in your belly</li>
<li>bowel cancer runs in your family, or you're over 50 and your bowel habits have changed</li>
<li>your symptoms wake you up at night</li>
<li>any unusual color lasts more than a few days or keeps changing, with no food or medicine to explain it, or comes with a fever, pain or diarrhea</li>
<li>yellow, greasy, foul-smelling poop keeps happening</li>
<li>your poop is pale, white or clay-colored for more than a day or two, even if your skin and eyes look normal</li>
</ul>
<p>Don't wait 3 weeks for blood, weight loss, a lump or pain that won't go away.</p>
<p><strong>Get seen the same day (an urgent appointment, urgent care, or an advice line such as NHS 111) if:</strong></p>
<ul>
<li>your poop is black and sticky or tar-like, or dark red, and no food or medicine explains it. Iron tablets and bismuth (Pepto-Bismol) can darken poop, but they don't usually make it sticky or tarry. If you take iron and your poop is tarry, or you feel dizzy or faint, get same-day advice.</li>
<li>your poop is pale or clay-colored and your skin or the whites of your eyes look yellow, or your pee is dark</li>
<li>you have bloody diarrhea</li>
<li>constipation comes with a fever, vomiting or lower back pain, or you can't pass gas</li>
</ul>
<p><strong>Call 911 (US), 999 (UK), 112 (EU) or your local emergency number if:</strong></p>
<ul>
<li>you're passing a lot of blood or clots, or the bleeding won't stop</li>
<li>you have sudden, severe belly pain</li>
<li>you're vomiting blood, or something that looks like coffee grounds</li>
<li>you feel faint, confused or very drowsy</li>
</ul>
<p>For adults. For babies and children, or if you're pregnant, ask your doctor or midwife.</p>
<p>See <a href="when-to-see-a-doctor-about-poop.html">when to see a doctor about poop</a> for all the warning signs.</p>""",
            },
        ],
        "faqs": [
            {"q": 'What color poop is bad?', "a": 'Black and tar-like, red with blood, or very pale and clay-colored poop can be signs of a problem and should be checked by a doctor. Black, tarry poop with no food or medicine to explain it needs same-day advice. Brown, and often green, are normal.'},
            {"q": 'Why is my poop green?', "a": 'Usually because of leafy greens, green food coloring, or food moving through quickly, as with diarrhea. If it lasts more than a few days with no food reason, mention it to a doctor.'},
            {"q": 'What does black poop mean?', "a": 'Iron tablets, bismuth medicines and black licorice can turn poop black, though iron and bismuth do not usually make it sticky or tarry. Black, sticky, tar-like poop without one of those reasons can mean bleeding higher in the gut. Get seen the same day.'},
            {"q": 'What does yellow poop mean?', "a": 'Yellow can come from foods like carrots or a fatty meal. Yellow, greasy, very smelly poop that is hard to flush can mean fat is not being absorbed, so tell a doctor if it keeps happening.'},
            {"q": 'Can beets make your poop red?', "a": 'Yes. Beets, cranberries, tomato juice and red food coloring can all tint poop red. If you have not eaten any of these, red could be blood and is worth checking with a doctor.'},
            {"q": 'When should I worry about pale poop?', "a": 'Pale, white or clay-colored poop can mean bile is not reaching the gut. If your skin or the whites of your eyes look yellow, or your pee is dark, get seen the same day. Otherwise, tell a doctor if it lasts more than a day or two.'},
        ],
        "sources": [
            {"name": 'Cleveland Clinic: What does my stool (poop) color mean?', "url": 'https://my.clevelandclinic.org/health/symptoms/stool-poop-color'},
            {"name": 'MedlinePlus: Black or tarry stools', "url": 'https://medlineplus.gov/ency/article/003130.htm'},
            {"name": 'MedlinePlus: Stools, pale or clay-colored', "url": 'https://medlineplus.gov/ency/article/003129.htm'},
            {"name": 'NHS: Bleeding from the bottom (rectal bleeding)', "url": 'https://www.nhs.uk/conditions/bleeding-from-the-bottom-rectal-bleeding/'},
            {"name": 'NHS: Symptoms of bowel cancer', "url": 'https://www.nhs.uk/conditions/bowel-cancer/symptoms/'},
        ],
        "related": ['bristol-stool-chart', 'when-to-see-a-doctor-about-poop', 'diarrhea-what-to-do'],
    },
    {
        'slug': 'when-to-see-a-doctor-about-poop',
        'title': 'Blood in Stool: When to See a Doctor About Your Poop',
        'description': "Blood in stool, black poop or a change lasting 3 weeks: the poop red flags worth a doctor's visit, which need same-day help, and what to tell them.",
        'h1': 'When to see a doctor about your poop',
        'short': "The poop red flags worth a call, and which ones can't wait",
        'minutes': 6,
        'answer': "See a doctor if you have blood in your stool or from your bottom, a change in your usual bowel habits that lasts more than three weeks, weight loss you can't explain, or tummy pain that keeps coming back. Get seen the same day for black, tar-like or dark red poop, bloody diarrhea, or pale poop with yellow skin or eyes. Call 911 (US), 999 (UK), 112 (EU) or your local emergency number for heavy bleeding, sudden severe tummy pain or vomiting blood.",
        "card_at": 6,
        "sections": [
            {
                "h2": 'Most changes pass on their own',
                "html": """<p>Poop changes all the time. A rich dinner, a stressful week, a long flight or a stomach bug can all change how often you go and what comes out. Most of these changes settle within a few days without any treatment.</p>
<p>A few signs are different. They are not a reason to panic, because many have simple, treatable causes. But they are worth a doctor's look, because they can sometimes point to something that needs care, and catching it early makes a difference. This guide lists those signs calmly, in order of how quickly you should act.</p>""",
            },
            {
                "h2": 'See a doctor soon if you have any of these',
                "id": 'talk-to-a-doctor-if-you-have-any-of-these',
                "html": """<p>Make an appointment with your doctor if:</p>
<ul>
<li><strong>A change in your bowel habits lasts more than 3 weeks.</strong> For example, poop that stays looser, harder, softer or thinner than normal, or going more often or less often.</li>
<li><strong>You see blood in your poop or on the toilet paper.</strong> This includes blood in the bowl or from your bottom.</li>
<li><strong>You&#x27;ve lost weight without trying, or feel unusually tired or short of breath.</strong> These can be signs of anemia from slow blood loss.</li>
<li><strong>Belly pain or bloating keeps coming back, or you can feel a lump in your belly.</strong></li>
<li><strong>Bowel cancer runs in your family, or you&#x27;re over 50 and your bowel habits have changed.</strong></li>
<li><strong>Your symptoms wake you up at night.</strong></li>
<li><strong>You often feel you need to poop,</strong> even right after you have been.</li>
</ul>
<p>Don&#x27;t wait 3 weeks for blood, weight loss, a lump or pain that won&#x27;t go away.</p>
<p>These symptoms are often caused by common conditions, such as hemorrhoids or irritable bowel syndrome. They still deserve a check, and doctors are used to talking about them. There is no need to feel embarrassed.</p>""",
            },
            {
                "h2": 'Get seen the same day if',
                "id": 'get-help-the-same-day-if',
                "html": """<p>Ask for an urgent appointment, go to urgent care, or call an advice line such as NHS 111 or your doctor&#x27;s after-hours line if:</p>
<ul>
<li>Your poop is black and sticky or tar-like, or dark red, and no food or medicine explains it. Iron tablets and bismuth (Pepto-Bismol) can darken poop, but they don&#x27;t usually make it sticky or tarry. If you take iron and your poop is tarry, or you feel dizzy or faint, get same-day advice.</li>
<li>Your poop is pale or clay-colored and your skin or the whites of your eyes look yellow, or your pee is dark.</li>
<li>You have bloody diarrhea.</li>
<li>Constipation comes with a fever, vomiting or lower back pain, or you can&#x27;t pass gas.</li>
<li>You have diarrhea with signs of dehydration, such as extreme thirst, peeing much less than usual, dark pee, or feeling dizzy or lightheaded.</li>
<li>You have diarrhea with a high fever, or six or more loose stools in a day.</li>
<li>You have severe pain in your tummy or bottom.</li>
</ul>""",
            },
            {
                "h2": 'Call 911 (US), 999 (UK), 112 (EU) or your local emergency number if',
                "id": 'call-911-or-go-to-the-emergency-room-if',
                "html": """<ul>
<li>You&#x27;re passing a lot of blood or clots, or the bleeding won&#x27;t stop.</li>
<li>You have sudden, severe belly pain.</li>
<li>You&#x27;re vomiting blood, or something that looks like coffee grounds.</li>
<li>You feel faint, confused or very drowsy.</li>
</ul>
<p>You can also go straight to the emergency room (A&amp;E in the UK). Do not drive yourself. Ask someone to take you, or call for an ambulance.</p>
<p>For adults. For babies and children, or if you&#x27;re pregnant, ask your doctor or midwife.</p>""",
            },
            {
                "h2": 'Blood in stool: what the color can tell you',
                "html": """<p>Where blood comes from often shows in its color:</p>
<ul>
<li><strong>Bright red blood</strong> usually comes from low down, near the bottom. It often shows on toilet paper or as streaks on the outside of poop. Common causes are hemorrhoids (piles) and small tears called anal fissures, which often follow constipation.</li>
<li><strong>Dark red or black, tar-like poop</strong> can mean bleeding higher up, in the stomach or upper gut. Blood turns dark as it is digested on the way down. This needs same-day medical advice, unless a food or medicine explains it.</li>
</ul>
<p>Some blood-thinning medicines raise the risk of bleeding in the gut, as do anti-inflammatory painkillers such as ibuprofen or naproxen. Do not stop a prescribed medicine on your own, but do tell your doctor about any bleeding. For more on what different shades mean, see our <a href="poop-color-chart.html">poop color chart</a>.</p>""",
            },
            {
                "h2": 'Why three weeks, and when not to wait',
                "id": 'why-three-weeks-is-the-number-to-remember',
                "html": """<p>Short changes are usually down to food, stress, travel or a bug. A change in your bowel habits that lasts more than three weeks is less likely to be a passing blip, which is why the NHS uses three weeks as a guide for changes like softer, looser or thinner poop.</p>
<p>Three weeks is for changes in your habits only. Don&#x27;t wait 3 weeks for blood, weight loss, a lump or pain that won&#x27;t go away, and get seen the same day for the signs listed above.</p>
<p>The tricky part is knowing when the change started. Memory blurs fast. "A few weeks" can mean ten days or two months. Noting the date when you first notice something unusual gives you, and your doctor, a firm answer. If you are not sure what your usual pattern is, our guide on <a href="how-often-should-you-poop.html">how often you should poop</a> explains the normal range.</p>""",
            },
            {
                "h2": 'What your doctor will want to know',
                "html": """<p>Doctors tend to ask the same handful of questions:</p>
<ul>
<li>How often are you going, and how is that different from usual?</li>
<li>What does your poop look like? Many will ask you to pick a <a href="bristol-stool-chart.html">Bristol stool chart</a> type.</li>
<li>Have you seen blood, mucus or black poop? How often?</li>
<li>Any pain, bloating, weight loss or tiredness?</li>
<li>Since when?</li>
<li>Which medicines and supplements do you take?</li>
<li>Does anyone in your family have bowel conditions, such as bowel cancer, celiac disease or inflammatory bowel disease?</li>
</ul>
<p>Bloop's doctor report PDF answers most of these on one page: how often you go, your Bristol types, colors, and flags such as blood, with dates. You log each visit with one tap and add the details only when you want to. Our guide to <a href="gastroenterologist-appointment.html">preparing for a gastroenterologist appointment</a> covers what else to bring.</p>""",
            },
            {
                "h2": 'If you are worried, ask',
                "html": """<p>This guide is general information, not a diagnosis. If something about your body worries you, even if it is not on this list, talk to a doctor. You know your own body best, and a short conversation is always better than weeks of wondering.</p>""",
            },
        ],
        "faqs": [
            {"q": 'When should I worry about blood in my stool?', "a": "Always mention blood in your stool to a doctor, and don't wait three weeks to do it. Get seen the same day for black, tarry or dark red poop, or bloody diarrhea. Call 911 (US), 999 (UK), 112 (EU) or your local emergency number for heavy bleeding or bleeding that won't stop."},
            {"q": 'Is bright red blood in stool serious?', "a": 'Bright red blood often comes from hemorrhoids or a small tear near the bottom, which are common and treatable. It can sometimes be a sign of something more serious, so it is still worth getting checked.'},
            {"q": 'Should I go to the ER for blood in my stool?', "a": 'Go to the emergency room, or call 911 (US), 999 (UK), 112 (EU) or your local emergency number, if bleeding does not stop, there is a lot of blood or large clots, or you feel faint or confused. For black, tarry or dark red poop, or bloody diarrhea, get seen the same day. Otherwise, contact your doctor for an appointment.'},
            {"q": 'What does black, tarry stool mean?', "a": "Black, sticky, tar-like stool can mean bleeding in the upper gut. Iron tablets, bismuth (Pepto-Bismol) and black licorice can darken poop, but iron and bismuth don't usually make it sticky or tarry. If no food or medicine explains it, or you take iron and your poop is tarry, get seen the same day."},
            {"q": 'How long should a change in bowel habits last before I see a doctor?', "a": "A change that lasts more than three weeks, such as looser, softer or thinner poop, or going much more or less often, is worth a visit. Don't wait three weeks for blood, weight loss, a lump or pain that won't go away, and get seen the same day for black or tarry poop."},
        ],
        "sources": [
            {"name": 'NHS: Bleeding from the bottom (rectal bleeding)', "url": 'https://www.nhs.uk/conditions/bleeding-from-the-bottom-rectal-bleeding/'},
            {"name": 'NHS: Symptoms of bowel cancer', "url": 'https://www.nhs.uk/conditions/bowel-cancer/symptoms/'},
            {"name": 'MedlinePlus: Black or tarry stools', "url": 'https://medlineplus.gov/ency/article/003130.htm'},
            {"name": 'NIDDK: Symptoms and causes of diarrhea', "url": 'https://www.niddk.nih.gov/health-information/digestive-diseases/diarrhea/symptoms-causes'},
            {"name": 'NIDDK: Diagnosis of irritable bowel syndrome', "url": 'https://www.niddk.nih.gov/health-information/digestive-diseases/irritable-bowel-syndrome/diagnosis'},
            {"name": 'NHS: Jaundice', "url": 'https://www.nhs.uk/conditions/jaundice/'},
            {"name": 'NIDDK: Symptoms and causes of constipation', "url": 'https://www.niddk.nih.gov/health-information/digestive-diseases/constipation/symptoms-causes'},
            {"name": 'NICE NG12: Suspected cancer: recognition and referral', "url": 'https://www.nice.org.uk/guidance/ng12'},
        ],
        "related": ['poop-color-chart', 'gastroenterologist-appointment', 'bristol-stool-chart'],
    },
    {
        'slug': 'constipation-relief',
        'title': 'Constipation Relief: 8 Ways to Get Things Moving',
        'description': 'Constipation relief: what helps, from fiber, water, movement, toilet timing and posture to when to ask a pharmacist about laxatives and when to see a doctor.',
        'h1': 'Constipation relief: what helps, and when to get help',
        'short': 'Fiber, water, timing and posture: what tends to help',
        'minutes': 6,
        'answer': "Most constipation eases with simple changes: add fiber slowly, drink more fluids, move every day, don't ignore the urge to go, and rest your feet on a low stool so your knees are above your hips. If that doesn't help within a few days to weeks, a pharmacist can suggest a short course of laxatives, and a doctor should check anything that lasts or comes with blood, weight loss or pain.",
        "card_at": 11,
        "sections": [
            {
                "h2": 'What counts as constipation',
                "html": """<p>Constipation means going less often than usual, or passing poop that is hard, dry or lumpy and difficult to get out. On the <a href="bristol-stool-chart.html">Bristol stool chart</a>, that usually means types 1 and 2. You might also strain, feel bloated, or feel like you have not fully emptied.</p>
<p>Fewer than three bowel movements a week is one sign doctors use. But remember that normal varies a lot. If you usually go every other day and still do, you are not constipated. See <a href="how-often-should-you-poop.html">how often should you poop</a> for the normal range.</p>
<p>Constipation is very common, and it is usually short-lived. NIDDK estimates that about 16 in 100 US adults have symptoms, and about 33 in 100 adults aged 60 and over.</p>""",
            },
            {
                "h2": 'Common causes',
                "html": """<ul>
<li>Not enough fiber or fluid.</li>
<li>Not moving enough, or sitting or lying down for long periods.</li>
<li>Often ignoring the urge to go.</li>
<li>Changes in diet or routine, including travel.</li>
<li>Side effects of medicines, such as opioid painkillers.</li>
<li>Stress, anxiety or depression.</li>
</ul>
<p>It is also more common during pregnancy, after giving birth, and in older adults. Occasionally it is a sign of another condition, which is why lasting constipation deserves a doctor's look.</p>""",
            },
            {
                "h2": '1. Add fiber, slowly',
                "html": """<p>Fiber adds bulk and helps poop hold water, so it is softer and easier to pass. Most adults eat less fiber than health guidelines suggest, and the NHS and NIDDK both advise adding more, a little at a time.</p>
<p>Good sources include:</p>
<ul>
<li>Fruit, such as apples, pears, raspberries and prunes.</li>
<li>Vegetables with most meals.</li>
<li>Whole grains: oats, whole-wheat bread and pasta, brown rice.</li>
<li>Beans, lentils and chickpeas.</li>
<li>Linseeds (flaxseeds), nuts and seeds.</li>
<li>Potatoes with the skins on.</li>
</ul>
<p>Add fiber a little at a time over a week or two. Adding a lot at once can cause gas and bloating.</p>
<p>The research on fiber is more mixed than the usual advice suggests. A 2025 guideline from the British Dietetic Association found too little evidence to recommend a general high-fiber diet for long-term constipation. It did find support, for specific outcomes, for a few foods and supplements: kiwi fruit, prunes, psyllium, rye bread and high-mineral water. Our guide to <a href="kiwi-for-constipation.html">kiwi for constipation</a> looks at what the kiwi trials found.</p>""",
            },
            {
                "h2": '2. Drink more fluids',
                "html": """<p>Fiber needs water to work. Drinking plenty helps keep poop soft, and it matters most as you add fiber. Water, clear soups and other drinks all count. Alcohol tends to dry you out, so cut back on it while you are constipated.</p>
<p>If you have a health condition, are pregnant, or have IBS, check with your doctor or a dietitian before making big changes to what you eat.</p>""",
            },
            {
                "h2": '3. Move every day',
                "html": """<p>Regular physical activity helps keep your bowels moving. You do not need a gym. A daily walk or run is enough to make a difference for many people. If you sit for most of the day, short walking breaks help too.</p>""",
            },
            {
                "h2": "4. Don't ignore the urge",
                "html": """<p>When you feel the need to go, go. Holding it in lets more water be drawn out of the poop, so it gets harder and more difficult to pass later. Ignoring the urge often can make constipation worse over time.</p>""",
            },
            {
                "h2": "5. Use your body's timing",
                "html": """<p>Eating wakes up your gut. When your stomach stretches after a meal, it sends a signal to your colon to move things along. This is called the gastrocolic reflex, and it is why many people go after breakfast.</p>
<p>Try to give yourself unhurried time in the bathroom after a meal, ideally at about the same time each day. A regular time and place helps your body settle into a rhythm.</p>""",
            },
            {
                "h2": '6. Try a footstool',
                "html": """<p>Resting your feet on a low stool while you sit on the toilet, so your knees are higher than your hips, can make it easier to go. Lean forward slightly and rest your elbows on your knees. Try not to strain hard.</p>""",
            },
            {
                "h2": '7. Look at your medicines',
                "html": """<p>Some medicines and supplements, including opioid painkillers, can cause constipation. If you think a medicine is the cause, talk to your doctor or pharmacist. Do not stop a prescribed medicine without advice.</p>""",
            },
            {
                "h2": '8. Ask a pharmacist about laxatives',
                "html": """<p>If diet and lifestyle changes have not helped, a pharmacist can recommend a laxative. According to the NHS, laxatives usually work within about three days and are meant for short-term use. Ask which type suits you, especially if you are pregnant, take other medicines, or have a health condition.</p>
<p>Changes to diet and routine can take a few days, or a few weeks, to make a difference, so give them time.</p>""",
            },
            {
                "h2": 'Find your own patterns',
                "id": 'find-out-what-works-for-you',
                "html": """<p>Everyone's gut responds a little differently. Keeping track of what you eat and drink alongside your bathroom visits shows what tends to line up with your better days, instead of guessing.</p>
<p>Bloop's daily check-in lets you note water, meals, food tags, activity, sleep and stress in a few taps. Once you have enough days, Insights compares the days after each habit with the days without it, so you can see what tends to line up with your better days. It shows patterns, not proof that one habit caused a change.</p>""",
            },
            {
                "h2": 'When to see a doctor',
                "html": """<p>Long-lasting constipation can sometimes lead to fecal impaction, where hard poop builds up in the rectum. A sign of this can be watery poop leaking around the blockage. That needs treatment from a health professional.</p>
<p><strong>See a doctor soon (make an appointment) if:</strong></p>
<ul>
<li>a change in your bowel habits (looser, harder, more often or less often) lasts more than 3 weeks</li>
<li>you see blood in your poop or on the toilet paper</li>
<li>you've lost weight without trying, or feel unusually tired or short of breath (possible signs of anemia)</li>
<li>belly pain or bloating keeps coming back, or you can feel a lump in your belly</li>
<li>bowel cancer runs in your family, or you're over 50 and your bowel habits have changed</li>
<li>your symptoms wake you up at night</li>
<li>constipation isn't improving with self-care or a pharmacy treatment, or it keeps coming back</li>
<li>you take a medicine that causes constipation, such as opioids</li>
<li>watery poop is leaking around hard poop you can't pass, a possible sign of fecal impaction</li>
</ul>
<p>Don't wait 3 weeks for blood, weight loss, a lump or pain that won't go away.</p>
<p><strong>Get seen the same day (an urgent appointment, urgent care, or an advice line such as NHS 111) if:</strong></p>
<ul>
<li>your poop is black and sticky or tar-like, or dark red, and no food or medicine explains it. Iron tablets and bismuth (Pepto-Bismol) can darken poop, but they don't usually make it sticky or tarry. If you take iron and your poop is tarry, or you feel dizzy or faint, get same-day advice.</li>
<li>your poop is pale or clay-colored and your skin or the whites of your eyes look yellow, or your pee is dark</li>
<li>you have bloody diarrhea</li>
<li>constipation comes with a fever, vomiting or lower back pain, or you can't pass gas</li>
</ul>
<p><strong>Call 911 (US), 999 (UK), 112 (EU) or your local emergency number if:</strong></p>
<ul>
<li>you're passing a lot of blood or clots, or the bleeding won't stop</li>
<li>you have sudden, severe belly pain</li>
<li>you're vomiting blood, or something that looks like coffee grounds</li>
<li>you feel faint, confused or very drowsy</li>
</ul>
<p>For adults. For babies and children, or if you're pregnant, ask your doctor or midwife.</p>
<p>See our full list of <a href="when-to-see-a-doctor-about-poop.html">poop warning signs</a>.</p>""",
            },
        ],
        "faqs": [
            {"q": 'How can I relieve constipation fast?', "a": 'Drink more fluids, get moving, and give yourself unhurried time on the toilet after a meal with your feet on a low stool. If that does not work, a pharmacist can suggest a laxative, which usually works within about three days.'},
            {"q": 'What foods help with constipation?', "a": 'High-fiber foods such as fruit (apples, pears, prunes, raspberries), vegetables, oats, whole grains, beans, lentils and linseeds. Some foods, such as kiwi fruit and prunes, have been tested in trials. Add them gradually and drink more as you do, and check with your doctor or a dietitian first if you have IBS or a health condition.'},
            {"q": 'How long is too long to be constipated?', "a": 'See a doctor if constipation does not improve with self-care or pharmacy treatment, keeps coming back, or comes with blood, weight loss or ongoing pain. Get seen the same day if it comes with a fever, vomiting or lower back pain, or you cannot pass gas.'},
            {"q": 'Does drinking water help constipation?', "a": 'Yes. Fluids help keep poop soft and help fiber work. It matters most when you are adding more fiber to your diet.'},
            {"q": 'Why does a footstool help you poop?', "a": 'Raising your knees above your hips changes your position on the toilet in a way many people find makes it easier to pass poop without straining.'},
        ],
        "sources": [
            {"name": 'NHS: Constipation', "url": 'https://www.nhs.uk/conditions/constipation/'},
            {"name": 'NIDDK: Definition and facts for constipation', "url": 'https://www.niddk.nih.gov/health-information/digestive-diseases/constipation/definition-facts'},
            {"name": 'NIDDK: Eating, diet and nutrition for constipation', "url": 'https://www.niddk.nih.gov/health-information/digestive-diseases/constipation/eating-diet-nutrition'},
            {"name": 'NIDDK: Symptoms and causes of constipation', "url": 'https://www.niddk.nih.gov/health-information/digestive-diseases/constipation/symptoms-causes'},
            {"name": 'NHS: How to get more fibre into your diet', "url": 'https://www.nhs.uk/live-well/eat-well/digestive-health/how-to-get-more-fibre-into-your-diet/'},
            {"name": 'Cleveland Clinic: Gastrocolic reflex', "url": 'https://my.clevelandclinic.org/health/body/gastrocolic-reflex'},
            {"name": 'Dimidi E, van der Schoot A, Barrett K, et al. British Dietetic Association guidelines for the dietary management of chronic constipation in adults. J Hum Nutr Diet. 2025;38(5):e70133. doi:10.1111/jhn.70133', "url": 'https://doi.org/10.1111/jhn.70133'},
        ],
        "related": ['kiwi-for-constipation', 'holiday-constipation', 'bristol-stool-chart'],
    },
    {
        'slug': 'diarrhea-what-to-do',
        'title': 'Diarrhea: What to Do and How Long It Lasts',
        'description': 'Diarrhea: what to do at home, how long diarrhea lasts in adults (usually 5 to 7 days), what to drink and eat, and the signs that need a doctor.',
        'h1': 'Diarrhea: what to do, how long it lasts, and when to worry',
        'short': 'How to stay hydrated, what to eat, and when to get help',
        'minutes': 6,
        'answer': 'Most diarrhea in adults gets better on its own within 5 to 7 days. The main thing to do is keep drinking: small, frequent sips of water or an oral rehydration solution. Eat when you feel able, and see a doctor if it lasts more than a week. Get seen the same day if it comes with blood, black or tarry poop, a high fever, severe pain or signs of dehydration.',
        "sections": [
            {
                "h2": 'What counts as diarrhea',
                "html": """<p>Diarrhea means passing loose, watery poop three or more times a day, or more often than is normal for you. On the <a href="bristol-stool-chart.html">Bristol stool chart</a>, that is types 6 (mushy, ragged pieces) and 7 (entirely liquid).</p>
<p>A single soft poop after a big meal is not diarrhea. Neither is going three times a day if your poop is formed and that is your usual. It is the combination of looser and more often that counts.</p>""",
            },
            {
                "h2": 'How long does diarrhea last?',
                "html": """<p>In adults, diarrhea usually stops within 5 to 7 days, according to the NHS. NIDDK describes three lengths:</p>
<table>
<thead><tr><th>Type</th><th>How long it lasts</th></tr></thead>
<tbody>
<tr><td>Acute</td><td>Less than a week, and usually goes away on its own. This is the most common kind.</td></tr>
<tr><td>Persistent</td><td>Longer than 2 weeks but less than 4 weeks.</td></tr>
<tr><td>Chronic</td><td>At least 4 weeks, whether constant or coming and going.</td></tr>
</tbody>
</table>
<p>Diarrhea that lasts longer than a week, or keeps coming back, is worth a doctor's visit.</p>""",
            },
            {
                "h2": 'Drink, little and often',
                "html": """<p>The main risk with diarrhea is losing too much fluid. Keep drinking, even if you do not feel like it.</p>
<ul>
<li><strong>Sip often.</strong> Small, frequent sips are easier to keep down than big drinks, especially if you feel sick.</li>
<li><strong>Water is the base.</strong> Clear broths also help.</li>
<li><strong>Oral rehydration solutions</strong> from a pharmacy replace salts and sugar as well as water. They are especially useful for older adults and people with other health conditions. Ask a pharmacist which to use.</li>
<li><strong>Skip fruit juice and soda.</strong> The NHS notes that these can make diarrhea worse.</li>
</ul>""",
            },
            {
                "h2": 'What to eat, and what to skip',
                "html": """<p>Eat when you feel able to. You do not need to fast, and in most cases you can go back to your normal diet as soon as you feel like eating. Plain, simple meals are often easiest at first.</p>
<p>NIDDK suggests avoiding a few things while you have acute diarrhea, because they can make it worse:</p>
<ul>
<li>Alcohol.</li>
<li>Drinks with caffeine, such as coffee, tea and some sodas.</li>
<li>Milk and other dairy products that contain lactose.</li>
<li>Fatty or fried food, pizza and fast food.</li>
<li>Very sweet drinks, juices, candy and desserts.</li>
<li>Sugar-free gum and candy, which contain sugar alcohols.</li>
</ul>
<p>If diarrhea keeps coming back, talk to a doctor before cutting foods out.</p>""",
            },
            {
                "h2": 'Common causes',
                "html": """<p>Most short bouts of diarrhea come from:</p>
<ul>
<li>A stomach bug (a virus) or food poisoning.</li>
<li>Something you ate or drank that did not agree with you, such as rich food or alcohol.</li>
<li>Stress or anxiety. Your gut and brain are closely linked, which is why nerves can send you running. See <a href="stress-and-your-gut.html">stress and your gut</a>.</li>
<li>Medicines, including antibiotics.</li>
</ul>
<p>Diarrhea that lasts longer or keeps returning can be a sign of irritable bowel syndrome (IBS), a food intolerance such as lactose intolerance, or another gut condition. A doctor can look into it. If you suspect food is involved, our <a href="ibs-food-diary.html">IBS food diary guide</a> explains how to track triggers.</p>""",
            },
            {
                "h2": 'Protect others',
                "html": """<p>If your diarrhea is caused by a bug, it can spread easily. Wash your hands with soap and water after using the bathroom and before preparing food. The NHS advises staying off work or school until you have had at least 48 hours without diarrhea or vomiting, and avoiding swimming pools for 48 hours after symptoms stop.</p>""",
            },
            {
                "h2": 'Medicines to stop diarrhea',
                "html": """<p>Anti-diarrhea medicines can help adults who need to stop diarrhea for a few hours, for example to travel. Ask a pharmacist first, as they are not right for everyone. Do not give them to children under 12 unless a doctor advises it.</p>""",
            },
            {
                "h2": 'Keep track while it lasts',
                "html": """<p>When you feel rough, it is hard to remember how many times you went or when it started. A quick note each time gives you a clear answer if you need to call a doctor.</p>
<p>With Bloop you can log each visit with one tap, mark the Bristol type, and flag blood if you see it. The daily check-in has room for fluids and medicines, and your history shows exactly how many days it has been.</p>""",
            },
            {
                "h2": 'When to see a doctor',
                "html": """<p>See a doctor soon (make an appointment) if:</p>
<ul>
<li>Diarrhea lasts more than 7 days, or keeps coming back.</li>
<li>You see blood in your poop or on the toilet paper.</li>
<li>You&#x27;ve lost weight without trying, or feel unusually tired or short of breath (possible signs of anemia).</li>
<li>Belly pain or bloating keeps coming back, or you can feel a lump in your belly.</li>
<li>Bowel cancer runs in your family, or you&#x27;re over 50 and your bowel habits have changed.</li>
<li>Diarrhea or other symptoms wake you up at night.</li>
<li>You are older or have a weakened immune system and are worried.</li>
</ul>
<p>Also tell your doctor if you&#x27;ve recently taken antibiotics or stayed in a hospital, if you&#x27;ve recently traveled abroad, or if inflammatory bowel disease (IBD) or celiac disease runs in your family.</p>
<p>US guidance from NIDDK is more cautious and suggests talking with a doctor if diarrhea lasts more than 2 days. If you are unsure, call your doctor's office and ask.</p>
<p>Get seen the same day (an urgent appointment, urgent care, or an advice line such as NHS 111) if:</p>
<ul>
<li>You have signs of dehydration: extreme thirst or a dry mouth, peeing much less than usual, dark pee, or feeling tired, dizzy or lightheaded.</li>
<li>You have six or more loose stools in a day.</li>
<li>You have a high fever.</li>
<li>You have severe pain in your tummy or bottom.</li>
<li>You have bloody diarrhea.</li>
<li>Your poop is black and sticky or tar-like, or dark red, and no food or medicine explains it. Iron tablets and bismuth (Pepto-Bismol) can darken poop, but they don&#x27;t usually make it sticky or tarry. If you take iron and your poop is tarry, or you feel dizzy or faint, get same-day advice.</li>
<li>Your poop is pale or clay-colored and your skin or the whites of your eyes look yellow, or your pee is dark.</li>
<li>You cannot keep any fluids down.</li>
</ul>
<p>Call 911 (US), 999 (UK), 112 (EU) or your local emergency number, or go to the emergency room, if:</p>
<ul>
<li>You&#x27;re passing a lot of blood or clots, or the bleeding won&#x27;t stop.</li>
<li>You have sudden, severe belly pain.</li>
<li>You&#x27;re vomiting blood, or something that looks like coffee grounds.</li>
<li>You feel faint, confused or very drowsy.</li>
<li>You have blue, gray, pale or blotchy skin, lips or tongue. On brown or black skin, this may be easier to see on the palms of the hands or the soles of the feet.</li>
</ul>
<p>Get advice sooner for babies, young children, older adults and anyone with a weakened immune system. See our full list of <a href="when-to-see-a-doctor-about-poop.html">when to see a doctor about poop</a>.</p>
<p>For adults. For babies and children, or if you&#x27;re pregnant, ask your doctor or midwife.</p>""",
            },
        ],
        "faqs": [
            {"q": 'How long does diarrhea last?', "a": 'In adults, it usually stops within 5 to 7 days and often sooner. See a doctor if it lasts more than a week or keeps coming back.'},
            {"q": 'What should I drink when I have diarrhea?', "a": 'Small, frequent sips of water, clear broth, or an oral rehydration solution from a pharmacy. Avoid alcohol, caffeine, fruit juice and soda, which can make it worse.'},
            {"q": 'What should I eat when I have diarrhea?', "a": 'Eat when you feel able, starting with plain, simple meals. Avoid fatty, fried and very sweet foods, dairy with lactose, and sugar-free candy until you feel better.'},
            {"q": 'When is diarrhea an emergency?', "a": 'Get seen the same day for signs of dehydration, bloody diarrhea, black or tarry poop, a high fever, severe pain, or if you cannot keep fluids down. Call 911 (US), 999 (UK), 112 (EU) or your local emergency number if you are vomiting blood, have sudden severe belly pain, or feel faint or confused.'},
            {"q": 'Should I stop diarrhea or let it run its course?', "a": 'Most diarrhea clears on its own, and staying hydrated is the priority. A pharmacist can tell you whether an anti-diarrhea medicine is suitable for you.'},
        ],
        "sources": [
            {"name": 'NHS: Diarrhoea and vomiting', "url": 'https://www.nhs.uk/conditions/diarrhoea-and-vomiting/'},
            {"name": 'NIDDK: Definition and facts for diarrhea', "url": 'https://www.niddk.nih.gov/health-information/digestive-diseases/diarrhea/definition-facts'},
            {"name": 'NIDDK: Symptoms and causes of diarrhea', "url": 'https://www.niddk.nih.gov/health-information/digestive-diseases/diarrhea/symptoms-causes'},
            {"name": 'NIDDK: Eating, diet and nutrition for diarrhea', "url": 'https://www.niddk.nih.gov/health-information/digestive-diseases/diarrhea/eating-diet-nutrition'},
            {"name": 'Cleveland Clinic: Bristol Stool Chart', "url": 'https://my.clevelandclinic.org/health/diagnostics/bristol-stool-chart'},
            {"name": 'NHS: Symptoms of bowel cancer', "url": 'https://www.nhs.uk/conditions/bowel-cancer/symptoms/'},
            {"name": 'NICE NG12: Suspected cancer: recognition and referral', "url": 'https://www.nice.org.uk/guidance/ng12'},
        ],
        "related": ['bristol-stool-chart', 'when-to-see-a-doctor-about-poop', 'ibs-food-diary'],
    },
    {
        'slug': 'ibs-food-diary',
        'title': 'IBS Food Diary: How to Find Your Trigger Foods',
        'description': 'How to keep an IBS food diary and symptom tracker: what to write down, common IBS trigger foods, how low FODMAP works, and how to spot patterns.',
        'h1': 'IBS food diary: how to find your trigger foods',
        'short': 'Find your own IBS triggers by tracking, not guessing',
        'minutes': 7,
        'answer': "An IBS food diary is a simple daily record of what you eat and drink next to your symptoms and bowel movements. After two weeks or so, it can show which foods line up with flare-ups. Common triggers include fatty or spicy food, caffeine, alcohol, fizzy drinks and, for some people, dairy, but everyone's list is different.",
        "sections": [
            {
                "h2": 'Why a food diary helps with IBS',
                "html": """<p>Irritable bowel syndrome (IBS) is a common condition that can cause stomach cramps, bloating, gas, diarrhea, constipation, or a mix. Symptoms tend to come and go in flare-ups. Food is one of the main things that can set them off, along with stress, alcohol, caffeine and some medicines.</p>
<p>The hard part is that triggers vary so much between people. A food that bothers one person can be fine for the next. Guessing often leads to cutting out more and more foods, which can make eating stressful and leave gaps in your diet.</p>
<p>A food diary replaces guessing with evidence. The NHS recommends keeping a diary of what you eat and any symptoms you get, so you can spot and avoid the things that trigger your IBS. It is also one of the most useful things you can bring to a doctor or dietitian.</p>""",
            },
            {
                "h2": 'What to write down',
                "html": """<p>A useful IBS symptom tracker covers four things each day:</p>
<ol>
<li><strong>Food and drink.</strong> What you had, roughly how much, and when. Include snacks, sauces, coffee and alcohol.</li>
<li><strong>Symptoms.</strong> Pain, cramps, bloating, gas, urgency. Note when they started and how bad they were, for example on a scale of 1 to 5.</li>
<li><strong>Bowel movements.</strong> Each visit, with the <a href="bristol-stool-chart.html">Bristol stool type</a> so "loose" and "hard" mean the same thing every time.</li>
<li><strong>Context.</strong> Stress, sleep, exercise, your period if you have one, and any medicines or supplements.</li>
</ol>
<p>Keep it short enough that you will actually do it. A quick note after each meal beats a detailed diary you give up on by day three.</p>
<p>Prefer paper? Print our free <a href="../printables/food-and-symptom-diary.html">food and symptom diary</a>: a week of daily pages, no email needed.</p>""",
            },
            {
                "h2": 'Common IBS trigger foods',
                "html": """<p>For people with sensitive guts, these are the usual suspects:</p>
<ul>
<li><strong>Fatty, fried or processed food.</strong></li>
<li><strong>Spicy food.</strong></li>
<li><strong>Caffeine.</strong> The NHS suggests cutting down on tea, coffee and other caffeinated drinks if you have IBS.</li>
<li><strong>Alcohol and fizzy drinks.</strong></li>
<li><strong>Dairy,</strong> for people who do not digest lactose well.</li>
<li><strong>Some fruit.</strong> The NHS suggests not eating too much fresh fruit in one day. A dietitian can help you find your amount.</li>
<li><strong>Hard-to-digest foods</strong> such as beans, cabbage and onions, which can cause gas and bloating.</li>
<li><strong>Sorbitol,</strong> a sweetener found in some sugar-free gum and candy.</li>
</ul>
<p>Eating habits matter too. Skipping or delaying meals, and eating very fast, can make symptoms worse for some people.</p>""",
            },
            {
                "h2": 'Lactose: not always all or nothing',
                "html": """<p>Lactose is the natural sugar in milk. If you do not digest it well, symptoms such as bloating, gas, tummy pain and diarrhea usually start within a few hours of eating it, according to NIDDK.</p>
<p>Lactose is not spread evenly across dairy foods. According to NIDDK, yogurt and hard cheeses like cheddar or Swiss are lower in lactose than other milk products, and many people who react to milk find them easier. Many people who react to milk can still have some dairy. A diary, and a doctor or dietitian, can help you find your own amount, instead of giving up dairy completely.</p>""",
            },
            {
                "h2": 'FODMAPs and the low-FODMAP diet',
                "html": """<p>FODMAPs (fermentable oligosaccharides, disaccharides, monosaccharides and polyols) are types of carbohydrate that the gut does not absorb well. They are found in foods such as onion, garlic, wheat, beans, some fruit and some dairy. In people with IBS they can cause gas, bloating and changes in poop.</p>
<p>The low-FODMAP diet is a short-term approach, not meant for life. Researchers who study FODMAPs, and dietitians who use the approach, describe it in stages. A 2022 review from the American Gastroenterological Association sets out three:</p>
<ol>
<li><strong>Restriction.</strong> High-FODMAP foods are swapped out for a short time, usually a few weeks.</li>
<li><strong>Reintroduction.</strong> Foods are added back one group at a time to see which ones you react to.</li>
<li><strong>Personalization.</strong> You settle into a long-term way of eating that brings back as many foods as you can, limiting only the ones that clearly bother you.</li>
</ol>
<p>UK and US gut guidelines, from NICE, the British Society of Gastroenterology and the American College of Gastroenterology, advise doing it with a dietitian trained in it. UK guidelines treat it as a next step when first-line diet advice has not helped. NIDDK says a doctor may suggest it. A food diary is the backbone of the reintroduction stage, because it is how you see which foods tend to line up with symptoms.</p>""",
            },
            {
                "h2": 'How to read your diary',
                "html": """<p>After a couple of weeks, look for patterns rather than single bad days:</p>
<ul>
<li><strong>Allow for delay.</strong> Symptoms can show up hours after a meal, or the next day. Compare each food with how you felt over the following day, not just the next hour.</li>
<li><strong>Look for repeats.</strong> One bad day after pizza is a coincidence. Five out of six is a pattern.</li>
<li><strong>Check the other columns.</strong> Sometimes the trigger is not food at all. A flare that lines up with a stressful week or a bad night's sleep points elsewhere. See <a href="stress-and-your-gut.html">stress and your gut</a>.</li>
<li><strong>Change one thing at a time.</strong> If you cut out three foods at once and feel better, you will not know which one mattered.</li>
</ul>
<p>Bloop can do this comparison for you. In the daily check-in, you tag foods such as dairy, spicy, fried and caffeine, along with water, sleep and stress. Once there are enough days on each side, Insights compares the day after each tag with the days without it, so a pattern shows up in your own data rather than in a guess.</p>""",
            },
            {
                "h2": 'Before you cut out a food group',
                "html": """<p>Talk to a doctor or dietitian before cutting out a whole food group, such as dairy or wheat. Cutting too much can make it harder to get enough nutrients, and some conditions need testing first. Celiac disease can only be tested for reliably while you still have gluten in your diet, so ask about testing before you cut it out.</p>
<p>Two weeks of diary entries gives your doctor or dietitian something solid to look at. Bloop's doctor report PDF adds your bowel movement frequency, types and flags on one page. See <a href="gastroenterologist-appointment.html">preparing for a gastroenterologist appointment</a> for what else to bring.</p>""",
            },
            {
                "h2": 'When to see a doctor',
                "html": """<p>A doctor can check for IBS and rule out other conditions. See a doctor soon (make an appointment) if:</p>
<ul>
<li>You think you have IBS and your symptoms have lasted more than four weeks, or diet changes and pharmacy medicines are not helping.</li>
<li>A change in your bowel habits (looser, harder, more often or less often) lasts more than 3 weeks.</li>
<li>Belly pain or bloating keeps coming back.</li>
<li>Bowel cancer runs in your family, or you&#x27;re over 50 and your bowel habits have changed.</li>
<li>Your symptoms wake you up at night.</li>
</ul>
<p>Don&#x27;t wait 3 weeks for blood, weight loss, a lump or pain that won&#x27;t go away.</p>
<p>Get seen the same day (ask for an urgent GP appointment or call NHS 111 in the UK, or use urgent care or your doctor&#x27;s same-day line) if you have:</p>
<ul>
<li>Bleeding from your bottom, blood in your poop, or bloody diarrhea.</li>
<li>Weight loss you cannot explain.</li>
<li>A hard lump or swelling in your tummy.</li>
<li>Shortness of breath, a racing heart (palpitations), or unusually pale skin, which can be signs of anemia.</li>
<li>Your poop is black and sticky or tar-like, or dark red, and no food or medicine explains it. Iron tablets and bismuth (Pepto-Bismol) can darken poop, but they don&#x27;t usually make it sticky or tarry. If you take iron and your poop is tarry, or you feel dizzy or faint, get same-day advice.</li>
<li>Your poop is pale or clay-colored and your skin or the whites of your eyes look yellow, or your pee is dark.</li>
<li>Constipation comes with a fever, vomiting or lower back pain, or you can&#x27;t pass gas.</li>
</ul>
<p>Call 911 (US), 999 (UK), 112 (EU) or your local emergency number if:</p>
<ul>
<li>You&#x27;re passing a lot of blood or clots, or the bleeding won&#x27;t stop.</li>
<li>You have sudden, severe belly pain.</li>
<li>You&#x27;re vomiting blood, or something that looks like coffee grounds.</li>
<li>You feel faint, confused or very drowsy.</li>
</ul>
<p>These signs can point to something other than IBS. Our guide to <a href="when-to-see-a-doctor-about-poop.html">when to see a doctor about poop</a> lists all the warning signs.</p>
<p>For adults. For babies and children, or if you&#x27;re pregnant, ask your doctor or midwife.</p>""",
            },
        ],
        "faqs": [
            {"q": 'How do I keep a food diary for IBS?', "a": 'Each day, note what you eat and drink and when, any symptoms and how bad they are, your bowel movements with the Bristol type, and context like stress and sleep. Keep it up for at least two weeks before looking for patterns.'},
            {"q": 'What are the most common IBS trigger foods?', "a": "Common triggers include fatty, fried or spicy food, caffeine, alcohol, fizzy drinks, dairy for people sensitive to lactose, and high-FODMAP foods like onion, garlic, wheat and beans. Everyone's triggers are different."},
            {"q": 'How long should I keep an IBS food diary?', "a": 'Two weeks is usually enough to start seeing patterns, and it gives a doctor or dietitian a clear picture. Keep going longer if you are testing foods one at a time.'},
            {"q": 'How long after eating do IBS symptoms start?', "a": 'It varies. Some reactions, such as to lactose, usually start within a few hours, while others show up later or the next day. That is why it helps to compare each food with the following day.'},
            {"q": 'Should I try the low-FODMAP diet on my own?', "a": 'Guidelines advise doing it with a dietitian who knows the approach. It is a short cut-back for a few weeks, then foods come back one at a time. It is not meant for life.'},
        ],
        "sources": [
            {"name": 'NHS: IBS diet, lifestyle and medicines', "url": 'https://www.nhs.uk/conditions/irritable-bowel-syndrome-ibs/diet-lifestyle-and-medicines/'},
            {"name": 'NHS: Symptoms of irritable bowel syndrome (IBS)', "url": 'https://www.nhs.uk/conditions/irritable-bowel-syndrome-ibs/symptoms/'},
            {"name": 'NIDDK: Eating, diet and nutrition for irritable bowel syndrome', "url": 'https://www.niddk.nih.gov/health-information/digestive-diseases/irritable-bowel-syndrome/eating-diet-nutrition'},
            {"name": 'NIDDK: Treatment for irritable bowel syndrome', "url": 'https://www.niddk.nih.gov/health-information/digestive-diseases/irritable-bowel-syndrome/treatment'},
            {"name": 'NIDDK: Eating, diet and nutrition for lactose intolerance', "url": 'https://www.niddk.nih.gov/health-information/digestive-diseases/lactose-intolerance/eating-diet-nutrition'},
            {"name": 'NIDDK: Symptoms and causes of lactose intolerance', "url": 'https://www.niddk.nih.gov/health-information/digestive-diseases/lactose-intolerance/symptoms-causes'},
            {"name": 'NICE CG61: Irritable bowel syndrome in adults: diagnosis and management (recommendation 1.2.1.8)', "url": 'https://www.nice.org.uk/guidance/cg61'},
            {"name": 'Vasant DH et al. British Society of Gastroenterology guidelines on the management of irritable bowel syndrome. Gut, 2021', "url": 'https://doi.org/10.1136/gutjnl-2021-324598'},
            {"name": 'Lacy BE et al. ACG Clinical Guideline: Management of Irritable Bowel Syndrome. American Journal of Gastroenterology, 2021', "url": 'https://doi.org/10.14309/ajg.0000000000001036'},
            {"name": 'Chey WD et al. AGA Clinical Practice Update on the Role of Diet in Irritable Bowel Syndrome: Expert Review. Gastroenterology, 2022', "url": 'https://doi.org/10.1053/j.gastro.2021.12.248'},
            {"name": 'Varney J et al. FODMAPs: food composition, defining cutoff values and international application. Journal of Gastroenterology and Hepatology, 2017', "url": 'https://doi.org/10.1111/jgh.13698'},
            {"name": 'NICE NG20: Coeliac disease: recognition, assessment and management', "url": 'https://www.nice.org.uk/guidance/ng20'},
            {"name": 'NHS: Symptoms of bowel cancer', "url": 'https://www.nhs.uk/conditions/bowel-cancer/symptoms/'},
            {"name": 'NICE NG12: Suspected cancer: recognition and referral', "url": 'https://www.nice.org.uk/guidance/ng12'},
        ],
        "related": ['stress-and-your-gut', 'gastroenterologist-appointment', 'diarrhea-what-to-do'],
    },
    {
        'slug': 'stress-and-your-gut',
        'title': 'Stress and IBS: How the Gut-Brain Connection Works',
        'description': 'Stress and IBS are closely linked through the gut-brain connection. Learn why nerves send you running, how stress affects digestion, and what helps.',
        'h1': 'Stress and your gut: the gut-brain connection, explained',
        'short': 'Why nerves send you running, and what helps',
        'minutes': 6,
        'answer': 'Your gut and brain are connected by nerves, and messages travel both ways. That is why stress can bring on butterflies, cramps or a sudden dash to the bathroom. Stress is a common trigger for IBS flare-ups, and therapies that target the gut-brain link, such as CBT and gut-directed hypnotherapy, can help.',
        "sections": [
            {
                "h2": 'Your gut and brain talk all the time',
                "html": """<p>Your digestive system has its own network of nerves, called the enteric nervous system. It lines the walls of your gut and controls much of digestion, speeding food up or slowing it down. It can work fairly independently, which is why it is sometimes called the "second brain."</p>
<p>That network is wired to your brain, mainly through the vagus nerve. Signals run in both directions. Your brain sends messages that affect how your gut moves, and your gut sends back information about what is going on inside it.</p>
<p>This two-way link is called the gut-brain connection, or gut-brain axis. It explains a lot of everyday experiences: the butterflies before a big moment, losing your appetite when you are upset, or needing the bathroom urgently before an exam or interview.</p>""",
            },
            {
                "h2": 'How stress affects your gut',
                "html": """<p>When you are stressed, your brain shifts your body into "fight or flight." Your gut is one of the places that feels it. Depending on the person and the moment, stress can:</p>
<ul>
<li>Make your gut move faster, leading to looser poop or urgency.</li>
<li>Slow things down, leading to constipation.</li>
<li>Make gut sensations feel stronger, so normal gas or movement feels painful or uncomfortable.</li>
</ul>
<p>When you feel calm and safe, the opposite "rest and digest" system takes over and digestion settles. That is one reason relaxation can help gut symptoms.</p>""",
            },
            {
                "h2": 'Stress and IBS',
                "html": """<p>Irritable bowel syndrome is now described by doctors as a disorder of gut-brain interaction, including in the 2021 UK guidelines from the British Society of Gastroenterology. NIDDK explains that IBS involves problems with how the brain and gut work together. That does not mean IBS is "all in your head." The symptoms are real and physical. It means the communication between gut and brain is part of the picture.</p>
<p>The NHS lists stress and anxiety among the triggers for IBS flare-ups. NIDDK also notes that anxiety and depression are more common in people with IBS, and Cleveland Clinic describes a significant overlap between gut-brain disorders and anxiety. The link can run in a loop: gut symptoms cause worry, and worry makes gut symptoms worse.</p>
<p>Food, caffeine, alcohol and some medicines can trigger flares too. If you are trying to work out which is which, an <a href="ibs-food-diary.html">IBS food diary</a> that includes stress and sleep helps you separate them.</p>""",
            },
            {
                "h2": 'What helps',
                "html": """<p>You cannot remove stress from life, but you can change how much it affects your gut:</p>
<ul>
<li><strong>Regular exercise.</strong> The NHS recommends plenty of exercise for people with IBS, and activity also helps keep bowels regular.</li>
<li><strong>Enough sleep.</strong> Tiredness and stress tend to feed each other.</li>
<li><strong>Ways to unwind that suit you.</strong> Walking, breathing exercises, yoga, time outdoors, or anything that genuinely relaxes you.</li>
<li><strong>Regular meals.</strong> Skipping meals or eating in a rush can add to symptoms.</li>
<li><strong>Cutting down on stressful situations</strong> where you can. NIDDK lists this as a lifestyle change that may help IBS.</li>
</ul>""",
            },
            {
                "h2": 'Talking therapies with good evidence',
                "html": """<p>For IBS, some psychological treatments target the gut-brain link directly. NIDDK lists three that doctors may recommend:</p>
<ul>
<li><strong>Cognitive behavioral therapy (CBT),</strong> which helps you change thought and behavior patterns that make symptoms worse.</li>
<li><strong>Gut-directed hypnotherapy,</strong> in which a trained therapist uses hypnosis focused on gut sensations.</li>
<li><strong>Relaxation training,</strong> which teaches you to relax your muscles and reduce stress.</li>
</ul>
<p>Newer gut guidelines support them too. The British Society of Gastroenterology (2021) and the American College of Gastroenterology (2021) both include gut-directed psychological therapies, such as CBT and gut-directed hypnotherapy, as options for IBS.</p>
<p>These are not a sign that your symptoms are imaginary. They work on the nerve signals between gut and brain. If stress clearly sets off your symptoms, ask your doctor whether one of them could help you.</p>""",
            },
            {
                "h2": 'See the link in your own record',
                "html": """<p>It is easy to suspect stress is behind a flare, but hard to know for sure. Tracking it alongside your bathroom visits turns a hunch into something you can see.</p>
<p>In Bloop's daily check-in, stress is one tap on a scale from 1 to 5, next to sleep, water, activity and food tags. Once there are enough days, Insights shows whether tense days tend to line up with changes in what follows, such as more visits or looser types on the <a href="bristol-stool-chart.html">Bristol stool chart</a>.</p>""",
            },
            {
                "h2": 'When to see a doctor',
                "html": """<p>Stress can explain a lot of gut symptoms, but it should not be assumed to be the cause of everything. See a doctor soon (make an appointment) if:</p>
<ul>
<li>Gut symptoms such as cramps, bloating, diarrhea or constipation have lasted more than four weeks.</li>
<li>A change in your bowel habits (looser, harder, more often or less often) lasts more than 3 weeks.</li>
<li>You see blood in your poop or on the toilet paper.</li>
<li>You&#x27;ve lost weight without trying, or feel unusually tired or short of breath (possible signs of anemia).</li>
<li>Belly pain or bloating keeps coming back, or you can feel a lump in your belly.</li>
<li>Bowel cancer runs in your family, or you&#x27;re over 50 and your bowel habits have changed.</li>
<li>Your symptoms wake you up at night.</li>
<li>Stress, anxiety or low mood is affecting your daily life. Your doctor can help with that too.</li>
</ul>
<p>Don&#x27;t wait 3 weeks for blood, weight loss, a lump or pain that won&#x27;t go away.</p>
<p>Get seen the same day (an urgent appointment, urgent care, or an advice line such as NHS 111) if:</p>
<ul>
<li>Your poop is black and sticky or tar-like, or dark red, and no food or medicine explains it. Iron tablets and bismuth (Pepto-Bismol) can darken poop, but they don&#x27;t usually make it sticky or tarry. If you take iron and your poop is tarry, or you feel dizzy or faint, get same-day advice.</li>
<li>Your poop is pale or clay-colored and your skin or the whites of your eyes look yellow, or your pee is dark.</li>
<li>You have bloody diarrhea.</li>
<li>Constipation comes with a fever, vomiting or lower back pain, or you can&#x27;t pass gas.</li>
</ul>
<p>Call 911 (US), 999 (UK), 112 (EU) or your local emergency number if:</p>
<ul>
<li>You&#x27;re passing a lot of blood or clots, or the bleeding won&#x27;t stop.</li>
<li>You have sudden, severe belly pain.</li>
<li>You&#x27;re vomiting blood, or something that looks like coffee grounds.</li>
<li>You feel faint, confused or very drowsy.</li>
</ul>
<p>See our full list of <a href="when-to-see-a-doctor-about-poop.html">poop warning signs</a>.</p>
<p>For adults. For babies and children, or if you&#x27;re pregnant, ask your doctor or midwife.</p>""",
            },
        ],
        "faqs": [
            {"q": 'Can stress cause IBS?', "a": 'Doctors are not sure exactly what causes IBS, but stress is a well-known trigger for flare-ups. IBS is described as a disorder of gut-brain interaction, so the link between stress and symptoms is real.'},
            {"q": 'Why does anxiety make me need to poop?', "a": 'Your brain and gut are connected by nerves. When you are anxious, signals from your brain can speed up your gut, which can cause urgency or loose poop.'},
            {"q": 'What is the gut-brain connection?', "a": 'It is the two-way communication between your brain and the nervous system in your gut, mainly through the vagus nerve. It is why emotions can affect digestion, and gut symptoms can affect mood.'},
            {"q": 'Can stress cause constipation?', "a": 'Yes. Stress, anxiety and depression are listed by the NHS as common causes of constipation. For some people stress slows the gut down, while for others it speeds it up.'},
            {"q": 'What therapy helps IBS caused by stress?', "a": 'Cognitive behavioral therapy (CBT), gut-directed hypnotherapy and relaxation training are all used for IBS. Ask your doctor whether one of them suits you.'},
        ],
        "sources": [
            {"name": 'Cleveland Clinic: The gut-brain connection', "url": 'https://my.clevelandclinic.org/health/body/the-gut-brain-connection'},
            {"name": 'NIDDK: Symptoms and causes of irritable bowel syndrome', "url": 'https://www.niddk.nih.gov/health-information/digestive-diseases/irritable-bowel-syndrome/symptoms-causes'},
            {"name": 'NIDDK: Treatment for irritable bowel syndrome', "url": 'https://www.niddk.nih.gov/health-information/digestive-diseases/irritable-bowel-syndrome/treatment'},
            {"name": 'NHS: Symptoms of irritable bowel syndrome (IBS)', "url": 'https://www.nhs.uk/conditions/irritable-bowel-syndrome-ibs/symptoms/'},
            {"name": 'NHS: IBS diet, lifestyle and medicines', "url": 'https://www.nhs.uk/conditions/irritable-bowel-syndrome-ibs/diet-lifestyle-and-medicines/'},
            {"name": 'NIDDK: Your digestive system and how it works', "url": 'https://www.niddk.nih.gov/health-information/digestive-diseases/digestive-system-how-it-works'},
            {"name": 'NHS: Constipation', "url": 'https://www.nhs.uk/conditions/constipation/'},
            {"name": 'Vasant DH et al. British Society of Gastroenterology guidelines on the management of irritable bowel syndrome. Gut, 2021', "url": 'https://doi.org/10.1136/gutjnl-2021-324598'},
            {"name": 'Lacy BE et al. ACG Clinical Guideline: Management of Irritable Bowel Syndrome. American Journal of Gastroenterology, 2021', "url": 'https://doi.org/10.14309/ajg.0000000000001036'},
            {"name": 'NHS: Symptoms of bowel cancer', "url": 'https://www.nhs.uk/conditions/bowel-cancer/symptoms/'},
            {"name": 'NICE NG12: Suspected cancer: recognition and referral', "url": 'https://www.nice.org.uk/guidance/ng12'},
        ],
        "related": ['ibs-food-diary', 'diarrhea-what-to-do', 'constipation-relief'],
    },
    {
        'slug': 'gastroenterologist-appointment',
        'title': 'Preparing for a Gastroenterologist Appointment',
        'description': 'Preparing for a gastroenterologist appointment: the questions a GI doctor will ask, what to track for two weeks before, what to bring and ask.',
        'h1': 'How to prepare for a gastroenterologist appointment',
        'short': "What they'll ask, what to track, and what to bring",
        'minutes': 6,
        'answer': "To prepare for a gastroenterologist appointment, track your bowel movements for about two weeks beforehand: how often you go, what it looks like (the Bristol type), and any blood, mucus or pain. Bring a list of your medicines and supplements, what you've already tried, and the questions you most want answered.",
        "sections": [
            {
                "h2": 'Why preparation makes a difference',
                "html": """<p>GI appointments are often short, and it is easy to freeze up or forget things once you are in the room. It is also hard to describe gut symptoms from memory. "It's been bad lately" does not tell a doctor much. "I've gone four times a day for three weeks, mostly type 6, with blood twice" tells them a lot.</p>
<p>A little preparation helps your gastroenterologist understand what is happening faster, and helps you leave with clear answers and next steps.</p>""",
            },
            {
                "h2": 'What a gastroenterologist will ask',
                "html": """<p>Most GI doctors ask about the same core things:</p>
<ul>
<li><strong>How often you go,</strong> and how that compares with your usual. See <a href="how-often-should-you-poop.html">how often should you poop</a>.</li>
<li><strong>What your poop looks like,</strong> often using the <a href="bristol-stool-chart.html">Bristol stool chart</a>.</li>
<li><strong>Blood, mucus or black poop,</strong> and how often you have seen it.</li>
<li><strong>Pain,</strong> where it is, and whether it changes after a bowel movement.</li>
<li><strong>Bloating, gas, nausea, weight loss or tiredness.</strong></li>
<li><strong>How long</strong> things have been different, and whether anything set it off, such as an infection, a new medicine or a stressful time.</li>
<li><strong>Your diet,</strong> and whether particular foods seem to make a difference.</li>
<li><strong>Your medicines and supplements.</strong></li>
<li><strong>Family history</strong> of digestive conditions such as celiac disease, inflammatory bowel disease or bowel cancer.</li>
</ul>
<p>A record answers these questions far better than memory.</p>""",
            },
            {
                "h2": 'Track for two weeks beforehand',
                "html": """<p>Logging every bowel movement for the two weeks before your appointment gives a clear picture. For each one, note:</p>
<ul>
<li>The date and time.</li>
<li>The Bristol type.</li>
<li>The color, if it is unusual. Our <a href="poop-color-chart.html">poop color chart</a> explains what colors mean.</li>
<li>Any blood, mucus, urgency, straining or pain.</li>
</ul>
<p>Days with no bowel movement are worth marking too. They are part of the pattern. If you suspect food or stress plays a part, add simple daily notes about meals, drinks, sleep and stress.</p>
<p>Bloop is built for exactly this. Each visit is one tap, with optional Bristol type, color, flags and notes. The daily check-in covers water, meals, food tags, sleep, activity, stress and medicines.</p>
<p>On paper, our free <a href="../printables/bowel-movement-log.html">bowel movement log</a> fits two weeks on one page, and the <a href="../printables/food-and-symptom-diary.html">food and symptom diary</a> covers meals and symptoms.</p>""",
            },
            {
                "h2": 'What to bring',
                "html": """<ul>
<li><strong>Your symptom record</strong> from the last two weeks or longer, ideally as a one-page summary.</li>
<li><strong>A list of every medicine, vitamin, herbal remedy and supplement</strong> you take, with doses. Include anything you take only now and then, like laxatives, anti-diarrhea medicine or painkillers.</li>
<li><strong>Allergies.</strong></li>
<li><strong>What you have already tried,</strong> such as changes to fiber, cutting out dairy, or pharmacy treatments, and whether they helped.</li>
<li><strong>Previous test results</strong> or letters from other doctors, if you have them.</li>
<li><strong>Your family history</strong> of gut conditions, as far as you know it.</li>
<li><strong>Your questions,</strong> written down.</li>
</ul>
<p>Bloop's doctor report PDF puts your frequency, Bristol types, colors and flags on one page you can print or share, so your gastroenterologist can see the pattern at a glance.</p>""",
            },
            {
                "h2": 'Write your questions down',
                "html": """<p>MedlinePlus, from the US National Library of Medicine, recommends making a list of questions and concerns before an appointment. Put the thing that worries you most at the top, so it gets answered even if time runs short. Some questions you might ask:</p>
<ul>
<li>What do you think could be causing my symptoms?</li>
<li>Do I need any tests? What do they involve, and how do I prepare?</li>
<li>Is there anything I should change in my diet or routine in the meantime?</li>
<li>Could any of my medicines be playing a part?</li>
<li>Which symptoms should make me call you, or seek urgent care?</li>
<li>When should I follow up, and how do I get my results?</li>
</ul>""",
            },
            {
                "h2": 'In the room',
                "html": """<ul>
<li><strong>Be specific and honest.</strong> GI doctors talk about poop all day. Nothing you say will surprise them, and accurate details lead to better care.</li>
<li><strong>Describe when it started</strong> and what makes it better or worse.</li>
<li><strong>Bring someone if it helps.</strong> A friend or family member can take notes and remember what was said.</li>
<li><strong>Ask until you understand.</strong> If something is unclear, ask again, or ask for it in writing.</li>
<li><strong>Before you leave,</strong> check what happens next and how to contact the office if you have more questions.</li>
</ul>""",
            },
            {
                "h2": "Don't wait for the appointment if things get worse",
                "html": """<p>If your symptoms change while you are waiting for your appointment, do not sit on them. Call your doctor or get urgent care if you have:</p>
<ul>
<li>Heavy bleeding from your bottom, or large clots.</li>
<li>Black or dark red poop, or bloody diarrhea.</li>
<li>Severe tummy pain.</li>
<li>Signs of dehydration, such as very little pee, dark pee, or feeling dizzy.</li>
<li>Vomiting with no poop or gas passing.</li>
</ul>
<p>Call 911 (US), 999 (UK), 112 (EU) or your local emergency number if bleeding does not stop or you feel faint. See <a href="when-to-see-a-doctor-about-poop.html">when to see a doctor about poop</a> for the full list.</p>""",
            },
        ],
        "faqs": [
            {"q": 'What should I bring to a gastroenterologist appointment?', "a": 'Bring a record of your bowel movements and symptoms, a list of all medicines and supplements, allergies, what you have already tried, any previous test results, and your written questions.'},
            {"q": 'What questions will a gastroenterologist ask?', "a": 'Expect questions about how often you go, what your poop looks like, any blood, mucus or pain, how long symptoms have lasted, your diet, medicines, and family history of digestive conditions.'},
            {"q": 'How long should I track symptoms before a GI appointment?', "a": 'About two weeks of logging every bowel movement gives a clear picture. Mark days with no bowel movement too, since they are part of the pattern.'},
            {"q": 'Is it embarrassing to talk to a doctor about poop?', "a": 'It can feel that way, but gastroenterologists discuss bowel habits every day. Clear, specific details help them help you.'},
            {"q": 'What does a gastroenterologist do at the first visit?', "a": 'Usually they take a detailed history of your symptoms, medicines and family history, may examine you, and decide whether any tests are needed.'},
        ],
        "sources": [
            {"name": 'MedlinePlus: Talking with your doctor', "url": 'https://medlineplus.gov/talkingwithyourdoctor.html'},
            {"name": 'NIDDK: Diagnosis of irritable bowel syndrome', "url": 'https://www.niddk.nih.gov/health-information/digestive-diseases/irritable-bowel-syndrome/diagnosis'},
            {"name": 'NHS: Bleeding from the bottom (rectal bleeding)', "url": 'https://www.nhs.uk/conditions/bleeding-from-the-bottom-rectal-bleeding/'},
            {"name": 'NHS: Symptoms of bowel cancer', "url": 'https://www.nhs.uk/conditions/bowel-cancer/symptoms/'},
            {"name": 'Cleveland Clinic: Bristol Stool Chart', "url": 'https://my.clevelandclinic.org/health/diagnostics/bristol-stool-chart'},
        ],
        "related": ['when-to-see-a-doctor-about-poop', 'bristol-stool-chart', 'ibs-food-diary'],
    },
    {
        'slug': 'holiday-constipation',
        'title': 'Constipation While Traveling: Holiday Tips That Help',
        'description': 'Constipation while traveling or over the holidays is common. Why rich food, flights and late nights slow your gut, and simple tips that help.',
        'h1': 'Holiday and travel constipation: why it happens and what helps',
        'short': 'Rich food, flights and late nights: keeping things moving',
        'minutes': 6,
        'answer': 'Constipation while traveling or over the holidays is common, because almost everything your gut is used to changes: meal times, sleep, fiber, fluids and how much you move. Drinking more water, adding fruit, vegetables or whole grains, keeping to your usual morning routine, and not putting off the urge to go all help. It usually settles within a few days.',
        "sections": [
            {
                "h2": 'Why holidays and travel slow things down',
                "html": """<p>Your gut likes routine. It gets used to when you eat, when you sleep, and when you usually go. Holidays and trips change almost all of that at once:</p>
<ul>
<li><strong>Richer food and less fiber.</strong> Party food, takeout and treats tend to be high in fat and low in fruit, vegetables and whole grains.</li>
<li><strong>Less water.</strong> It is easy to drink less on a travel day, and alcohol and dry airplane cabins add to it.</li>
<li><strong>More sitting.</strong> Long drives, flights and afternoons on the couch.</li>
<li><strong>Later nights and new time zones,</strong> which throw off your body clock and your usual bathroom time.</li>
<li><strong>Unfamiliar bathrooms.</strong> Many people put off going when they are not at home, which makes constipation worse.</li>
<li><strong>Stress,</strong> from travel itself or from busy family gatherings.</li>
<li><strong>Changes to medicines,</strong> such as missed doses or new ones taken on the trip.</li>
</ul>
<p>NIDDK lists travel and changes in daily routine among the common causes of constipation. A few days off your usual is normal. Cleveland Clinic notes that travel constipation often settles within a couple of days, or once you are home again.</p>""",
            },
            {
                "h2": 'Water and fiber, without spoiling the fun',
                "html": """<p>You do not need to skip the celebrations. Small swaps add up:</p>
<ul>
<li><strong>Keep a glass of water going</strong> alongside other drinks, and have one between alcoholic drinks.</li>
<li><strong>Carry a water bottle</strong> on travel days and refill it whenever you can.</li>
<li><strong>Add fiber where it is easy.</strong> A clementine, an apple, a handful of nuts, a bowl of oatmeal at breakfast, or vegetables on the side all count.</li>
<li><strong>Pack fiber-rich snacks</strong> for the journey, such as fruit, whole-grain crackers or nuts.</li>
<li><strong>Go easy on very fatty foods</strong> where you can. Cleveland Clinic suggests limiting things like chips, pizza, cheese and candy when you are prone to travel constipation.</li>
</ul>
<p>If you are adding a lot more fiber than usual, add it gradually and drink more with it, or gas and bloating can follow. If you have IBS or a health condition, check with your doctor or a dietitian before adding a lot more fiber.</p>""",
            },
            {
                "h2": 'On the move',
                "html": """<ul>
<li><strong>Keep to your usual morning time if you can.</strong> Eating breakfast triggers the gastrocolic reflex, a signal that tells your colon to move things along. Giving yourself unhurried time after breakfast helps your gut keep time, even in a new place.</li>
<li><strong>Don't put off the urge.</strong> Even if the bathroom is not ideal, going when you feel the need is better than holding it in.</li>
<li><strong>Get up and walk.</strong> On a plane or long drive, stand up, stretch or walk around when you can. At your destination, a daily walk helps.</li>
<li><strong>Bring a little routine with you.</strong> Similar sleep and meal times make it easier for your body to adjust.</li>
<li><strong>Try a footstool position.</strong> Resting your feet on something low so your knees are above your hips can make it easier to go. A bathroom trash can or a stack of books works in a pinch.</li>
</ul>""",
            },
            {
                "h2": 'When it goes the other way',
                "html": """<p>Not everyone slows down. Rich food and alcohol can make poop looser instead. If that happens, sip water often, keep the next meal plain, and go easy on alcohol, caffeine and fatty food for a day or two. It usually settles on its own within a few days.</p>
<p>If you get diarrhea while abroad, be careful with fluids and food hygiene, and see our guide on <a href="diarrhea-what-to-do.html">what to do about diarrhea</a> for how to stay hydrated.</p>""",
            },
            {
                "h2": 'If you need more help',
                "html": """<p>If water, fiber and movement are not doing the trick after a few days, a pharmacist can suggest a laxative suitable for short-term use. Check with a pharmacist or doctor first if you are pregnant, take other medicines, or have a health condition. Our full guide to <a href="constipation-relief.html">constipation relief</a> covers more options.</p>""",
            },
            {
                "h2": 'Know your usual, even away from home',
                "html": """<p>When you are traveling, it is hard to remember when you last went. Was it two days ago or three? Bloop's Home Screen widget shows your last visit at a glance, and because Bloop learns your usual gap between visits, it is easier to tell a normal travel day from a real slowdown.</p>
<p>Your log stays on your phone, with no account needed, so it works the same wherever you are. If something does need a doctor, your log already has the dates they will ask about.</p>""",
            },
            {
                "h2": 'When to see a doctor',
                "html": """<p>Holiday changes usually pass once your routine returns. Holidays or not, these are the signs worth acting on.</p>
<p><strong>See a doctor soon (make an appointment) if:</strong></p>
<ul>
<li>a change in your bowel habits (looser, harder, more often or less often) lasts more than 3 weeks</li>
<li>you see blood in your poop or on the toilet paper</li>
<li>you've lost weight without trying, or feel unusually tired or short of breath (possible signs of anemia)</li>
<li>belly pain or bloating keeps coming back, or you can feel a lump in your belly</li>
<li>bowel cancer runs in your family, or you're over 50 and your bowel habits have changed</li>
<li>your symptoms wake you up at night</li>
<li>constipation doesn't improve after a couple of weeks, or keeps coming back</li>
</ul>
<p>Don't wait 3 weeks for blood, weight loss, a lump or pain that won't go away.</p>
<p><strong>Get seen the same day (an urgent appointment, urgent care, or an advice line such as NHS 111) if:</strong></p>
<ul>
<li>your poop is black and sticky or tar-like, or dark red, and no food or medicine explains it. Iron tablets and bismuth (Pepto-Bismol) can darken poop, but they don't usually make it sticky or tarry. If you take iron and your poop is tarry, or you feel dizzy or faint, get same-day advice.</li>
<li>your poop is pale or clay-colored and your skin or the whites of your eyes look yellow, or your pee is dark</li>
<li>you have bloody diarrhea</li>
<li>constipation comes with a fever, vomiting or lower back pain, or you can't pass gas</li>
</ul>
<p><strong>Call 911 (US), 999 (UK), 112 (EU) or your local emergency number if:</strong></p>
<ul>
<li>you're passing a lot of blood or clots, or the bleeding won't stop</li>
<li>you have sudden, severe belly pain</li>
<li>you're vomiting blood, or something that looks like coffee grounds</li>
<li>you feel faint, confused or very drowsy</li>
</ul>
<p>For adults. For babies and children, or if you're pregnant, ask your doctor or midwife.</p>
<p>See <a href="when-to-see-a-doctor-about-poop.html">when to see a doctor about poop</a> for all the warning signs.</p>""",
            },
        ],
        "faqs": [
            {"q": 'Why do I get constipated when I travel?', "a": 'Travel changes your meal times, sleep, fluids, fiber and activity all at once, and many people put off going in unfamiliar bathrooms. Stress and time zone changes add to it.'},
            {"q": 'How do you relieve constipation while traveling?', "a": 'Drink more water, eat fruit, vegetables and whole grains where you can, walk around during long journeys, keep to your usual morning routine, and go when you feel the urge.'},
            {"q": 'How long does travel constipation last?', "a": 'It often settles within a couple of days, or once you are home and back in your routine. See a doctor if it lasts more than a couple of weeks or comes with blood. Get seen the same day if it comes with a fever, vomiting or lower back pain, or you cannot pass gas, and get emergency help for sudden, severe belly pain.'},
            {"q": 'Can holiday food cause constipation?', "a": 'Yes. Rich, fatty food, less fiber, less water, more alcohol and more sitting can all slow your gut down. For some people, rich food and alcohol cause looser poop instead.'},
            {"q": 'Should I take a laxative on vacation?', "a": 'Try water, fiber and movement first. If they do not help after a few days, a pharmacist can suggest a laxative for short-term use that suits you.'},
        ],
        "sources": [
            {"name": 'Cleveland Clinic: Why you get constipated while traveling', "url": 'https://health.clevelandclinic.org/travel-constipation'},
            {"name": 'NHS: Constipation', "url": 'https://www.nhs.uk/conditions/constipation/'},
            {"name": 'NIDDK: Symptoms and causes of constipation', "url": 'https://www.niddk.nih.gov/health-information/digestive-diseases/constipation/symptoms-causes'},
            {"name": 'NIDDK: Eating, diet and nutrition for constipation', "url": 'https://www.niddk.nih.gov/health-information/digestive-diseases/constipation/eating-diet-nutrition'},
            {"name": 'Cleveland Clinic: Gastrocolic reflex', "url": 'https://my.clevelandclinic.org/health/body/gastrocolic-reflex'},
        ],
        "related": ['constipation-relief', 'how-often-should-you-poop', 'diarrhea-what-to-do'],
    },
    {
        "slug": "kiwi-for-constipation",
        "from": "the British Dietetic Association, published trials and other cited sources",
        "title": "Kiwi for Constipation: What the Research Says",
        "description": "Does kiwi help with constipation? What the 2025 British Dietetic Association guideline and the trials found, skin or no skin, who should be careful, and how to see if it helps you.",
        "h1": "Kiwi for constipation: what the research says",
        "short": "What the trials found, skin or no skin, and who should be careful",
        "minutes": 6,
        "answer": "Kiwifruit may help with long-term constipation. The British Dietetic Association's 2025 guidelines suggest whole kiwifruit as one option, based on small trials. In those trials, people who ate kiwi every day for four weeks went slightly more often, about as well as with psyllium, a fiber supplement, and with fewer side effects. The evidence is low-certainty, and some trials were funded by a kiwifruit company. Check with your doctor or a dietitian if you have a health condition.",
        "card_at": 6,
        "sections": [
            {"h2": 'What the guidelines say', "html": """<p>In 2025 the British Dietetic Association (BDA), the UK's professional body for dietitians, published its first guidelines on diet for chronic constipation in adults. Kiwifruit is one of a handful of foods and supplements it suggests for specific outcomes, along with psyllium, rye bread and high-mineral water.</p>
<p>The details matter. In the studies the BDA reviewed, whole kiwifruit was compared with psyllium, a fiber supplement doctors often suggest. Kiwi:</p>
<ul>
<li>helped about as many people as psyllium did</li>
<li>led to slightly more bowel movements a week</li>
<li>didn't make poop softer than psyllium did</li>
<li>made no difference to straining</li>
</ul>
<p>The BDA rated the evidence as low or very low certainty, and made its kiwi advice a "qualified" one: it may suit some people, not everyone.</p>"""},
            {"h2": 'What the trials looked like', "html": """<p>In the main trials, people ate kiwifruit every day for four weeks, usually the flesh without the skin.</p>
<ul>
<li><strong>A US trial (2021)</strong> of 79 adults with chronic constipation compared green kiwi, prunes and psyllium. On the main measure, results were similar for all three. Kiwi had the fewest side effects, and fewer people were unhappy with it.</li>
<li><strong>A trial in New Zealand, Italy and Japan (2023)</strong> of 184 people, including some with IBS with constipation, compared green kiwi with psyllium. People went slightly more often on kiwi. It was funded by Zespri, a kiwifruit company.</li>
<li><strong>A small New Zealand trial (2019)</strong> of 32 women with mild constipation tested gold kiwifruit. It was co-funded by Zespri and the New Zealand government.</li>
</ul>
<p>People in these trials knew what they were eating, which can affect how they report symptoms. A 2022 review of the research called the evidence "low certainty" and said larger, better trials are needed.</p>"""},
            {"h2": 'Why kiwi might help', "html": """<p>Kiwi fiber swells and holds a lot of water, which may make poop softer and easier to pass. Scientists are also studying an enzyme in kiwi called actinidin, but it isn't clear whether it plays a part.</p>
<p>Capsules and powders made from kiwi aren't the same as the fruit. The BDA found they didn't help how often people went or what their poop was like.</p>"""},
            {"h2": 'Skin or no skin?', "html": """<p>The trials mostly used kiwi without the skin, and that's what the BDA suggests. The skin adds extra fiber, which might help, but it hasn't been tested for constipation and may bring more bloating or gas.</p>"""},
            {"h2": 'Who should be careful', "html": """<ul>
<li><strong>Kiwi allergy.</strong> Kiwi is one of the most common foods behind pollen food syndrome, where fresh fruit makes your mouth or throat itch. It can also react with a latex allergy. Reactions are usually mild but can rarely be serious. Don't eat kiwi if it gives you symptoms.</li>
<li><strong>Kidney disease.</strong> Kiwi is fairly high in potassium. If you have kidney disease or have been told to limit potassium, check with your kidney team first.</li>
<li><strong>IBS or another gut condition.</strong> Check with your doctor or a dietitian before changing what you eat, especially if you're already following advice from them.</li>
</ul>
<p>We don't give amounts on this site. If you'd like to try kiwi, ask your doctor, pharmacist or a dietitian what's sensible for you.</p>"""},
            {"h2": 'How to tell if it helps you', "html": """<ol>
<li><strong>Start with your usual.</strong> Log each poop and its <a href="bristol-stool-chart.html">Bristol type</a> for a week or two before you change anything.</li>
<li><strong>Change one thing at a time.</strong> If you add kiwi and more water and a walk all at once, you won't know what helped.</li>
<li><strong>Give it four weeks.</strong> That's how long the trials ran. A day or two tells you very little.</li>
<li><strong>Compare against your own usual,</strong> not a textbook number: how often you go, your usual type, and how much you strain.</li>
</ol>
<p>On paper, our free <a href="../printables/bowel-movement-log.html">bowel movement log</a> fits two weeks on one page. For other things that help, see <a href="constipation-relief.html">constipation relief</a>.</p>"""},
            {"h2": 'When to see a doctor', "html": """<p>Kiwi is a food, not a treatment for a health problem. Long-lasting constipation can sometimes lead to fecal impaction, where hard poop builds up in the rectum. A sign of this can be watery poop leaking around the blockage. That needs treatment from a health professional.</p>
<p><strong>See a doctor soon (make an appointment) if:</strong></p>
<ul>
<li>a change in your bowel habits (looser, harder, more often or less often) lasts more than 3 weeks</li>
<li>you see blood in your poop or on the toilet paper</li>
<li>you've lost weight without trying, or feel unusually tired or short of breath (possible signs of anemia)</li>
<li>belly pain or bloating keeps coming back, or you can feel a lump in your belly</li>
<li>bowel cancer runs in your family, or you're over 50 and your bowel habits have changed</li>
<li>your symptoms wake you up at night</li>
<li>constipation isn't improving with self-care or a pharmacy treatment, or it keeps coming back</li>
<li>you take a medicine that causes constipation, such as opioids</li>
<li>watery poop is leaking around hard poop you can't pass, a possible sign of fecal impaction</li>
</ul>
<p>Don't wait 3 weeks for blood, weight loss, a lump or pain that won't go away.</p>
<p><strong>Get seen the same day (an urgent appointment, urgent care, or an advice line such as NHS 111) if:</strong></p>
<ul>
<li>your poop is black and sticky or tar-like, or dark red, and no food or medicine explains it. Iron tablets and bismuth (Pepto-Bismol) can darken poop, but they don't usually make it sticky or tarry. If you take iron and your poop is tarry, or you feel dizzy or faint, get same-day advice.</li>
<li>your poop is pale or clay-colored and your skin or the whites of your eyes look yellow, or your pee is dark</li>
<li>you have bloody diarrhea</li>
<li>constipation comes with a fever, vomiting or lower back pain, or you can't pass gas</li>
</ul>
<p><strong>Call 911 (US), 999 (UK), 112 (EU) or your local emergency number if:</strong></p>
<ul>
<li>you're passing a lot of blood or clots, or the bleeding won't stop</li>
<li>you have sudden, severe belly pain</li>
<li>you're vomiting blood, or something that looks like coffee grounds</li>
<li>you feel faint, confused or very drowsy</li>
</ul>
<p>For adults. For babies and children, or if you're pregnant, ask your doctor or midwife.</p>
<p>See our full list of <a href="when-to-see-a-doctor-about-poop.html">poop warning signs</a>.</p>"""},
        ],
        "faqs": [
            {"q": 'Do kiwis help with constipation?', "a": "They may help a little. In small trials, people who ate kiwifruit every day for four weeks went slightly more often, about as well as with psyllium and with fewer side effects. The British Dietetic Association's 2025 guidelines suggest whole kiwi as one option, but the evidence is low-certainty."},
            {"q": 'How many kiwis should I eat for constipation?', "a": "We don't give amounts. The trials used a set number every day for four weeks. Ask your doctor, pharmacist or a dietitian what's sensible for you, especially if you have kidney disease or another health condition."},
            {"q": 'Should I eat the kiwi skin?', "a": "The trials mostly used kiwi without the skin, and that's what the British Dietetic Association suggests. The skin adds fiber but hasn't been tested for constipation and may cause more bloating or gas."},
            {"q": 'How long does kiwi take to work for constipation?', "a": "The trials ran for four weeks, so give any change at least that long before deciding. If your constipation lasts, comes with blood or weight loss, or isn't getting better, see a doctor."},
            {"q": 'Are gold kiwis as good as green?', "a": "Most of the research used green kiwifruit. One small trial of 32 women tested gold kiwifruit, so there's less to go on."},
            {"q": 'Kiwi or prunes for constipation?', "a": "A 2021 US trial compared kiwi, prunes and psyllium and found similar results, with the fewest side effects on kiwi. Either can be worth trying. Check with your doctor or a dietitian if you have IBS or a health condition."},
        ],
        "sources": [
            {"name": 'Dimidi E, van der Schoot A, Barrett K, et al. British Dietetic Association guidelines for the dietary management of chronic constipation in adults. J Hum Nutr Diet. 2025;38(5):e70133. doi:10.1111/jhn.70133', "url": 'https://doi.org/10.1111/jhn.70133'},
            {"name": "BDA: The BDA's first evidence-based dietary guidelines for chronic constipation are now available (2025)", "url": 'https://www.bda.uk.com/resource/the-bda-s-first-evidence-based-dietary-guidelines-for-chronic-constipation-are-now-available.html'},
            {"name": 'Chey SW, Chey WD, Jackson K, Eswaran S. Exploratory comparative effectiveness trial of green kiwifruit, psyllium, or prunes in US patients with chronic constipation. Am J Gastroenterol. 2021;116(6):1304-1312. doi:10.14309/ajg.0000000000001149', "url": 'https://doi.org/10.14309/ajg.0000000000001149'},
            {"name": 'Gearry R, Fukudo S, Barbara G, et al. Consumption of 2 green kiwifruits daily improves constipation and abdominal comfort: results of an international multicenter randomized controlled trial. Am J Gastroenterol. 2023;118(6):1058-1068. doi:10.14309/ajg.0000000000002124', "url": 'https://doi.org/10.14309/ajg.0000000000002124'},
            {"name": 'Eady SL, Wallace AJ, Butts CA, et al. The effect of "Zesy002" kiwifruit (Actinidia chinensis var. chinensis) on gut health function: a randomised cross-over clinical trial. J Nutr Sci. 2019;8:e18. doi:10.1017/jns.2019.14', "url": 'https://doi.org/10.1017/jns.2019.14'},
            {"name": 'Eltorki M, Leong R, Ratcliffe EM. Kiwifruit and kiwifruit extracts for treatment of constipation: a systematic review and meta-analysis. Can J Gastroenterol Hepatol. 2022;2022:7596920. doi:10.1155/2022/7596920', "url": 'https://doi.org/10.1155/2022/7596920'},
            {"name": 'Allergy UK: Oral allergy syndrome (pollen food syndrome) factsheet', "url": 'https://www.allergyuk.org/resources/oral-allergy-syndrome-pollen-food-syndrome-factsheet/'},
            {"name": 'National Kidney Foundation: Potassium and your CKD diet', "url": 'https://www.kidney.org/kidney-topics/potassium-your-ckd-diet'},
            {"name": 'NHS: Constipation', "url": 'https://www.nhs.uk/conditions/constipation/'},
        ],
        "related": ['constipation-relief', 'bristol-stool-chart', 'how-often-should-you-poop'],
    },
]
