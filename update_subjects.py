import re
from pathlib import Path

pages = {
    'English.html': {
        'title': 'English — ExamInfo',
        'heading': 'English',
        'icon': 'bi bi-book',
        'badges': ['Grammar', 'Comprehension', 'Vocabulary', 'Poetry', 'Writing'],
        'active': 'English.html',
        'theory': [
            ('Define a common noun and a proper noun with examples.',
             'A common noun names general people, places, or things (e.g. teacher, school), while a proper noun names a specific person, place, or thing and begins with a capital letter (e.g. Mr. John, Lagos).'),
            ('Give two examples of adjectives and explain their function.',
             'Adjectives describe or modify nouns. Examples: "happy" in "happy child" and "blue" in "blue sky".'),
            ('Explain the subject and predicate of a sentence.',
             'The subject tells who or what the sentence is about. The predicate tells what the subject does or what happens to it.'),
            ('What is a simile? Give an example.',
             'A simile compares two things using "like" or "as". Example: "He is as brave as a lion."'),
            ('Why is punctuation important? Name two punctuation marks.',
             'Punctuation helps the reader understand meaning and pauses. Examples are the full stop (.) and the question mark (?).')
        ],
        'questions': [
            ('She ___ to school yesterday.', ['goes', 'went', 'go', 'gone'], 1),
            ('Choose the correct plural form of "lady".', ['ladies', 'ladyes', 'lady', 'ladeses'], 0),
            ('Which word is a pronoun?', ['table', 'She', 'green', 'laugh'], 1),
            ('Choose the correct article: "___ apple a day keeps the doctor away."', ['A', 'An', 'The', 'No article'], 1),
            ('Which word is a noun?', ['Oluwaseun', 'happy', 'slowly', 'they'], 0),
            ('What is the antonym of "cheap"?', ['expensive', 'small', 'easy', 'near'], 0),
            ('Which sentence is correct?', ["He don't like it.", "He doesn't like it.", 'He not like it.', "He doesn't likes it."], 1),
            ('Choose the correct past tense: "He ___ his homework."', ['do', 'does', 'did', 'done'], 2),
            ('What is the meaning of the word "joyful"?', ['angry', 'sad', 'happy', 'tired'], 2),
            ('Identify the subject in "The students read the story."', ['story', 'students', 'read', 'the'], 1),
            ('Choose the correct conjunction: "She is tall ___ strong."', ['and', 'but', 'or', 'so'], 0),
            ('Which sentence uses a question mark correctly?', ['What is your name.', 'What is your name?', 'What is your name!', 'What is your name,'], 1),
            ('Which is a compound word?', ['sunshine', 'sing', 'apple', 'run'], 0),
            ('What is the comparative form of "good"?', ['gooder', 'better', 'best', 'more good'], 1),
            ('Choose the correct preposition: "The book is ___ the table."', ['on', 'in', 'at', 'with'], 0),
            ('What is the plural of "leaf"?', ['leafs', 'leafes', 'leaves', 'leaf'], 2),
            ('Which sentence is in the future tense?', ['She eats.', 'She ate.', 'She will eat.', 'She eating.'], 2),
            ('Choose the correct pronoun: "___ am ready."', ['He', 'She', 'I', 'They'], 2),
            ('What is the opposite of "difficult"?', ['hard', 'easy', 'near', 'fast'], 1),
            ('What is the past participle of "write"?', ['wrote', 'written', 'writing', 'write'], 1),
        ]
    },
    'History.html': {
        'title': 'History — ExamInfo',
        'heading': 'History',
        'icon': 'bi bi-hourglass-split',
        'badges': ['Pre-colonial', 'Colonial Rule', 'Independence', 'Tradition', 'Leaders'],
        'active': 'History.html',
        'theory': [
            ('What is colonialism?',
             'Colonialism is when one country takes control of another country and rules it from afar, often to use its resources and people.'),
            ('Name one effect of British rule in Nigeria.',
             'One effect was the introduction of new schools, laws and roads. It also changed traditional systems of government.'),
            ('Mention one traditional political system in Nigeria.',
             'Examples include the emirate system among the Hausa-Fulani and the Obaship among the Yoruba.'),
            ('What was the League of Nations?',
             'The League of Nations was an international organization formed after World War I to keep peace and settle disputes between countries.'),
            ('Why is Independence Day celebrated?',
             'Independence Day is celebrated to remember the day a country became free from foreign rule and began governing itself.')
        ],
        'questions': [
            ('Which event began Nigeria\'s colonial period?', ['Independence', 'Amalgamation', 'Civil War', 'Republic'], 1),
            ('Who was the first Prime Minister of independent Nigeria?', ['Nnamdi Azikiwe', 'Obafemi Awolowo', 'Abubakar Tafawa Balewa', 'Ahmadu Bello'], 2),
            ('What is a traditional ruler called among the Yoruba?', ['Emir', 'Oba', 'Obi', 'Sarki'], 1),
            ('Which country colonized Nigeria?', ['France', 'Portugal', 'Britain', 'Spain'], 2),
            ('When did Nigeria gain independence?', ['1960', '1950', '1970', '1980'], 0),
            ('What was the purpose of the Amalgamation of 1914?', ['To divide Nigeria', 'To unite Northern and Southern Nigeria', 'To declare war', 'To grant independence'], 1),
            ('Which age group is studied in pre-colonial history?', ['Modern age', 'Ancient history', 'Traditional era', 'Digital era'], 2),
            ('Who was a famous traditional ruler in Northern Nigeria?', ['Obafemi Awolowo', 'Emir', 'Queen', 'President'], 1),
            ('What is a palace?', ['A school', 'A king\'s home', 'A market', 'A church'], 1),
            ('Which of these is a national symbol of Nigeria?', ['School bag', 'Eagle', 'Shoe', 'Tree'], 1),
            ('What do historians study?', ['Weather only', 'Plants only', 'Past events', 'Future events'], 2),
            ('What was one benefit of building railways during colonial times?', ['More poverty', 'Faster transport', 'Less travel', 'Higher taxes'], 1),
            ('Who helped Nigeria become independent?', ['Citizens', 'Colonizers', 'Animals', 'Machines'], 0),
            ('Which river is important in Nigerian history?', ['Nile', 'Amazon', 'River Niger', 'Thames'], 2),
            ('What is a monument?', ['A building or statue that remembers the past', 'A type of food', 'A transport vehicle', 'A school subject'], 0),
            ('What does the word "dynasty" refer to?', ['A type of food', 'A family of rulers', 'A game', 'A song'], 1),
            ('Who led the anti-colonial movement in Nigeria?', ['Sokoto Caliphate', 'Civil servants', 'Freedom fighters', 'Farmers'], 2),
            ('Which people are found in Nigerian history?', ['Astronauts only', 'Farmers only', 'Different ethnic groups', 'Only foreigners'], 2),
            ('What is a tradition?', ['A long-held custom or belief', 'A new invention', 'A machine', 'A building'], 0),
            ('What does independence mean?', ['Being ruled by others', 'Freedom to govern oneself', 'Never changing', 'Always moving'], 1),
        ]
    },
    'Nve.html': {
        'title': 'National Value Education — ExamInfo',
        'heading': 'National Value Education',
        'icon': 'bi bi-people',
        'badges': ['Citizenship', 'Leadership', 'Rights', 'Ethics', 'Community'],
        'active': 'Nve.html',
        'theory': [
            ('What is citizenship?',
             'Citizenship is being a member of a country and having rights and responsibilities within that country.'),
            ('Why is respect for elders important?',
             'Respect for elders helps keep peace in the family and society because elders are honored for their experience and guidance.'),
            ('What does good leadership mean?',
             'Good leadership means guiding others fairly, listening to them and making decisions that benefit the group.'),
            ('Name two basic rights every child should have.',
             'Every child should have the right to education and the right to be protected from harm.'),
            ('Why is discipline important in school?',
             'Discipline helps students learn better, follow rules, and treat others kindly so the school runs smoothly.')
        ],
        'questions': [
            ('What is one duty of a citizen?', ['To break rules', 'To vote or obey laws', 'To waste water', 'To fight'], 1),
            ('Which shows good behaviour?', ['Littering', 'Helping others', 'Stealing', 'Shouting'], 1),
            ('Who should students listen to at school?', ['Strangers', 'Teachers', 'Pets', 'Nobody'], 1),
            ('Which is a right of every child?', ['To be abused', 'To learn at school', 'To be ignored', 'To steal'], 1),
            ('What is honesty?', ['Telling lies', 'Being truthful', 'Hiding things', 'Cheating'], 1),
            ('Why should we keep our environment clean?', ['To make it dirty', 'To prevent sickness', 'To waste time', 'To confuse people'], 1),
            ('Which action shows respect?', ['Ignoring', 'Listening carefully', 'Fighting', 'Calling names'], 1),
            ('What is the meaning of unity?', ['Being divided', 'Working together', 'Being lonely', 'Sleeping'], 1),
            ('Which helps good health?', ['Eating rubbish', 'Washing hands', 'Skipping meals', 'Dirty water'], 1),
            ('What does responsibility mean?', ['Caring for duties', 'Playing only', 'Running away', 'Hiding things'], 0),
            ('Who can be a leader?', ['Anyone who guides others well', 'Only old people', 'Only rich people', 'Only teachers'], 0),
            ('Which is a good value?', ['Greed', 'Kindness', 'Laziness', 'Rudeness'], 1),
            ('What is patriotism?', ['Love for the country', 'Hating the country', 'Ignoring the country', 'Leaving the country'], 0),
            ('What does fairness mean?', ['Treating people equally', 'Treating people badly', 'Choosing favourites', 'Being selfish'], 0),
            ('Which is a bad habit?', ['Sharing', 'Lying', 'Helping', 'Listening'], 1),
            ('What is community service?', ['Working together to help others', 'Fighting neighbours', 'Forgetting friends', 'Stealing'], 0),
            ('Which is a responsibility at home?', ['Breaking things', 'Cleaning your room', 'Ignoring chores', 'Sleeping all day'], 1),
            ('What is patriotism?', ['Love for the country', 'Hating the country', 'Laziness', 'Greed'], 0),
            ('Which is a value taught in school?', ['Respect', 'Disrespect', 'Cruelty', 'Laziness'], 0),
            ('Why is teamwork useful?', ['It makes work harder', 'It helps people achieve more together', 'It causes fights', 'It wastes time'], 1),
        ]
    },
    'Pvs.html': {
        'title': 'Pre-vocational Studies — ExamInfo',
        'heading': 'Pre-vocational Studies',
        'icon': 'bi bi-tools',
        'badges': ['Agriculture', 'Home Economics', 'Crafts', 'Business', 'Skills'],
        'active': 'Pvs.html',
        'theory': [
            ('What is vocational education?',
             'Vocational education teaches practical skills that prepare students for jobs and trades, such as tailoring or carpentry.'),
            ('Give one example of a vocational skill.',
             'Examples include sewing, woodwork, cooking, or computer repairs.'),
            ('What is entrepreneurship?',
             'Entrepreneurship is starting and running a business, often by selling goods or services and making profits.'),
            ('Why is hygiene important in food preparation?',
             'Hygiene helps prevent illness by keeping food and cooking areas clean and safe.'),
            ('Name one crop grown in Nigeria.',
             'Examples include cassava, maize, yam, rice, or millet.')
        ],
        'questions': [
            ('Which tool is used for cutting cloth?', ['Hammer', 'Scissors', 'Spade', 'Screwdriver'], 1),
            ('What is agriculture?', ['Study of stars', 'Growing crops and keeping animals', 'Playing games', 'Singing'], 1),
            ('Which is a food that grows in the ground?', ['Yam', 'Rice', 'Fish', 'Bread'], 0),
            ('Which item is made in a craft workshop?', ['Book', 'Bread', 'Basket', 'Shoe'], 2),
            ('What is the main aim of entrepreneurship?', ['To work for others', 'To start and grow a business', 'To waste money', 'To avoid work'], 1),
            ('Which is good hygiene in the kitchen?', ['Dirty hands', 'Clean hands', 'Spitting', 'Throwing food'], 1),
            ('What does a gardener do?', ['Builds houses', 'Grows plants and vegetables', 'Teaches in school', 'Drives cars'], 1),
            ('Which of these is a home economics topic?', ['Chemistry', 'Cooking', 'History', 'Music'], 1),
            ('What is a carpenter trained to do?', ['Sew clothes', 'Build furniture', 'Treat patients', 'Teach maths'], 1),
            ('Which tool is used for nailing?', ['Saw', 'Pliers', 'Hammer', 'Brush'], 2),
            ('What is a seed?', ['A small plant part that can grow', 'A type of animal', 'A cooking tool', 'A book'], 0),
            ('Which crop is a root crop?', ['Cassava', 'Rice', 'Maize', 'Beans'], 0),
            ('Why is teamwork important in vocational work?', ['It makes work harder', 'It helps finish tasks faster', 'It causes noise', 'It wastes time'], 1),
            ('Which is a skill used in tailoring?', ['Typing', 'Stitching', 'Running', 'Reading'], 1),
            ('What does a baker do?', ['Paints walls', 'Bakes bread and pastries', 'Fixes machines', 'Teaches'], 1),
            ('Which is a source of raw material?', ['Tree, clay, and fabric', 'Computer, phone, and television', 'Car, bike, and bus', 'Pencil, rubber, and paper'], 0),
            ('What is a workshop?', ['A place to watch movies', 'A place where goods are made', 'A place to sleep', 'A place to eat'], 1),
            ('Which is a useful safety rule?', ['Run in work areas', 'Wear protective gear', 'Leave tools on the floor', 'Touch hot objects'], 1),
            ('Which occupation uses a needle and thread?', ['Electrician', 'Tailor', 'Driver', 'Teacher'], 1),
            ('What is a plan in business?', ['A list of steps to sell goods or services', 'A type of food', 'A school subject', 'A sport'], 0),
        ]
    },
    'Bst.html': {
        'title': 'Basic Science & Technology — ExamInfo',
        'heading': 'Basic Science & Technology',
        'icon': 'bi bi-flask',
        'badges': ['Living Things', 'Energy', 'Health', 'Environment', 'Machines'],
        'active': 'Bst.html',
        'theory': [
            ('What is energy?',
             'Energy is the ability to do work or cause change. It can make things move, heat up or light up.'),
            ('Name three states of matter.',
             'The three states of matter are solid, liquid and gas.'),
            ('What is photosynthesis?',
             'Photosynthesis is the process by which plants use sunlight to make food from water and carbon dioxide.'),
            ('Why is clean water important?',
             'Clean water is important for drinking, cooking and staying healthy because it prevents sickness.'),
            ('What is a simple machine? Give an example.',
             'A simple machine is a tool that makes work easier. Example: lever, wheel and axle, or pulley.')
        ],
        'questions': [
            ('Discharge of untreated domestics sewage affects the following except', ['Soil', 'Water', 'Noise', 'Air'], 2),
            ('The following quantities are measured in joules except_____', ['Potential energy', 'Kinetic energy', 'Chemical energy', 'Mass'], 3),
            ('What is the state of water at 100°C?', ['Solid', 'Liquid', 'Gas', 'Plasma'], 2),
            ('Which of these is a source of light?', ['Mirror', 'Candle', 'Pencil', 'Table'], 1),
            ('What is the job of roots in a plant?', ['Make food', 'Absorb water and minerals', 'Produce seeds', 'Create light'], 1),
            ('What is the human body system that fights disease?', ['Circulatory system', 'Nervous system', 'Immune system', 'Digestive system'], 2),
            ('Windmill can be used to _____', ['Geberate petroleum', 'grind cereals crops', 'harvest rice', 'cultivate crops'], 1),
            ('What does a thermometer measure?', ['Weight', 'Length', 'Temperature', 'Pressure'], 2),
            ('How many athletes makes up a relay race?', ['two', 'three', 'four', 'five'], 2),
            ('What is the colour of oxygen in its natural state?', ['Blue', 'Green', 'Colourless', 'Red'], 2),
            ('Convention cannot occur in______', ['solids', 'liquids', 'gasses', 'liquid abd gasses'], 0),
            ('What is the main gas plants take in during photosynthesis?', ['Oxygen', 'Carbon dioxide', 'Nitrogen', 'Hydrogen'], 1),
            ('Which action helps keep the environment clean?', ['Throwing litter on the floor', 'Burning plastic', 'Sorting waste properly', 'Wasting water'], 2),
            ('One of the following is not a skill in volley ball', ['Throwing', 'Diging', 'Serving', 'volley'], 0),
            ('_____ exist between people living in urban area and those living in rural area', ['digital divide', 'digital exchange', 'DBMS', 'database'], 0),
            ('What is the boiling point of water at sea level?', ['0°C', '50°C', '100°C', '200°C'], 2),
            ('A vehicle of mass 5000kg has a velocity of 10m/s, calculate the kinetic energy of the vehicle', ['2.5j', '2500j', '25000j', '25j'], 2),
            ('What is the force that pulls objects toward Earth?', ['Friction', 'Magnetism', 'Gravity', 'Electricity'], 2),
            ('The metal clamp used for holding a work piece while sawingor chiselling is called a_____', ['Bench holdfast', 'Bench hook', 'G-clamp', 'Sash-Clamp'], 2),
            ('The milky liquid extracted from a rubber tree is called_____', ['plastic', 'rubber', 'latex', 'syntax'], 2),
        ]
    },
    'Business.html': {
        'title': 'Business Studies — ExamInfo',
        'heading': 'Business Studies',
        'icon': 'bi bi-briefcase',
        'badges': ['Trade', 'Accounting', 'Banking', 'Marketing', 'Customers'],
        'active': 'Business.html',
        'theory': [
            ('What is trade?',
             'Trade is the buying and selling of goods and services between people or businesses.'),
            ('What is profit?',
             'Profit is the money left after all business costs have been paid.'),
            ('What is the role of a bank?',
             'A bank keeps money safe, gives loans and helps people pay bills.'),
            ('Why is saving important for a business?',
             'Saving helps a business pay for future needs, emergencies and expansion.'),
            ('What is a consumer?',
             'A consumer is a person who buys and uses goods or services.'),
        ],
        'questions': [
            ('Which activity is part of business?', ['Watching TV', 'Selling goods', 'Sleeping', 'Running'], 1),
            ('Who buys goods from a shop?', ['Producer', 'Customer', 'Teacher', 'Driver'], 1),
            ('What is a store?', ['A place to keep money', 'A place to sell goods', 'A place to play', 'A place to study'], 1),
            ('What does a cashier do?', ['Sings songs', 'Counts money and serves customers', 'Builds houses', 'Drives buses'], 1),
            ('What is a profit?', ['A loss', 'Money after expenses', 'A type of food', 'A rule'], 1),
            ('Which of these is a business asset?', ['Table', 'Idea', 'Shoe', 'Book'], 0),
            ('What is marketing?', ['Playing sports', 'Telling customers about goods', 'Sleeping', 'Washing clothes'], 1),
            ('What is a cheque used for?', ['To write a note', 'To pay money from a bank account', 'To cook food', 'To drive a car'], 1),
            ('Which is a service?', ['Rice', 'Haircut', 'Oil', 'Shoe'], 1),
            ('What is a customer?', ['Seller', 'Buyer', 'Driver', 'Teacher'], 1),
            ('What is the main goal of most businesses?', ['To lose money', 'To make profit', 'To make friends', 'To travel'], 1),
            ('Which document records money received and spent?', ['Diary', 'Ledger', 'Map', 'Calendar'], 1),
            ('What does supply mean?', ['Amount of goods available for sale', 'Amount of rain', 'Amount of sleep', 'Amount of noise'], 0),
            ('What is demand?', ['People wanting goods or services', 'A type of food', 'A machine', 'A building'], 0),
            ('Which is a bank service?', ['Washing dishes', 'Saving money', 'Driving cars', 'Painting walls'], 1),
            ('Who is a producer?', ['A buyer', 'A seller or maker of goods', 'A policeman', 'A student'], 1),
            ('What is an invoice?', ['A list of items sold and their prices', 'A type of food', 'A game', 'A song'], 0),
            ('What is a business plan?', ['A map', 'A plan showing how a business will run', 'A song', 'A book'], 1),
            ('Which is a marketing activity?', ['Ignoring customers', 'Advertising products', 'Hiding goods', 'Breaking items'], 1),
            ('Why is good customer service important?', ['It makes customers happy and loyal', 'It scares people', 'It wastes time', 'It causes fights'], 0),
        ]
    },
    'Cca.html': {
        'title': 'Cultural & Creative Arts — ExamInfo',
        'heading': 'Cultural & Creative Arts',
        'icon': 'bi bi-palette',
        'badges': ['Music', 'Dance', 'Drama', 'Visual Art', 'Crafts'],
        'active': 'Cca.html',
        'theory': [
            ('Name one form of visual art.',
             'A form of visual art is painting, drawing, sculpture or pottery.'),
            ('What is rhythm in music?',
             'Rhythm is the pattern of beats or timing in a piece of music.'),
            ('Give one function of drama.',
             'Drama can teach lessons, tell stories, or show how people behave.'),
            ('What is craft?',
             'Craft is making objects by hand, such as baskets, pottery or beadwork.'),
            ('Why is cultural art important?',
             'Cultural art helps people keep their traditions alive and express their identity.'),
        ],
        'questions': [
            ('Which of these is a musical instrument?', ['Table', 'Guitar', 'Book', 'Chair'], 1),
            ('What do dancers use in a performance?', ['Paint', 'Movement', 'Maths', 'Water'], 1),
            ('Which art form uses colour and brushes?', ['Music', 'Drama', 'Painting', 'Cooking'], 2),
            ('What does a sculptor make?', ['Songs', 'Drama scripts', 'Statues', 'Food'], 2),
            ('Which is part of a theatre?', ['Stage', 'Wheel', 'Plant', 'Road'], 0),
            ('What is a costume in drama?', ['A type of food', 'Clothes actors wear', 'A building', 'A song'], 1),
            ('Which activity is a craft?', ['Sewing a shirt', 'Running fast', 'Singing only', 'Reading a book'], 0),
            ('Which colour is made by mixing red and white?', ['Purple', 'Pink', 'Green', 'Orange'], 1),
            ('What is a rhythm?', ['A kind of fruit', 'A beat pattern in music', 'A classroom', 'A drawing tool'], 1),
            ('Which tool is used for drawing?', ['Spade', 'Brush', 'Hammer', 'Knife'], 1),
            ('What is drama?', ['A play or performance', 'A mathematics class', 'A cooking recipe', 'A train'], 0),
            ('Which is a visual art material?', ['Clay', 'Soap', 'Electricity', 'Rice'], 0),
            ('Which work uses sound and poetry?', ['Music', 'Carpentry', 'Agriculture', 'Banking'], 0),
            ('A painter usually works with?', ['Music notes', 'Paint and canvas', 'Food and water', 'Phone apps'], 1),
            ('Which is a performing art?', ['Dance', 'Table', 'Road', 'Plant'], 0),
            ('Why do artists use sketching?', ['To plan their work', 'To cook food', 'To sell goods', 'To drive cars'], 0),
            ('Which is a creative job?', ['Doctor', 'Actor', 'Pilot', 'Judge'], 1),
            ('What makes a good costume?', ['Dirty clothes', 'Appropriate and colourful clothes', 'Heavy rocks', 'Long papers'], 1),
            ('Which is a craft material?', ['Clay', 'Soap', 'Electricity', 'Glass'], 0),
            ('What does an audience do?', ['Perform on stage', 'Watch the show', 'Sell goods', 'Cook food'], 1),
        ]
    },
    'Crs.html': {
        'title': 'Christian Religious Studies — ExamInfo',
        'heading': 'Christian Religious Studies',
        'icon': 'bi bi-book',
        'badges': ['Bible', 'Faith', 'Worship', 'Morality', 'Prayer'],
        'active': 'Crs.html',
        'theory': [
            ('What is prayer?',
             'Prayer is talking to God, thanking him, praising him and asking for help.'),
            ('Name one commandment.',
             'One commandment is "You shall not steal." It teaches people to do what is right.'),
            ('What is worship?',
             'Worship is honouring and praising God through songs, prayers and obedience.'),
            ('Why should Christians help the poor?',
             'Helping the poor shows love, compassion and obeys God\'s teaching to care for others.'),
            ('What is the Bible?',
             'The Bible is the holy book of Christians. It contains God\'s word and teachings.'),
        ],
        'questions': [
            ('Who was born in Bethlehem?', ['Moses', 'David', 'Jesus', 'Elijah'], 2),
            ('What is the first book of the Bible?', ['Genesis', 'Exodus', 'Matthew', 'Psalms'], 0),
            ('What does "Amen" mean?', ['Goodbye', 'Truly', 'Maybe', 'Never'], 1),
            ('Who built the ark?', ['Noah', 'Abraham', 'Moses', 'Joseph'], 0),
            ('Which is a Christian symbol?', ['Star', 'Cross', 'Hammer', 'Book'], 1),
            ('What is the golden rule in Christian teaching?', ['Do unto others as you would have them do unto you', 'Do whatever you want', 'Ignore others', 'Take everything'], 0),
            ('Who was the mother of Jesus?', ['Martha', 'Mary', 'Sarah', 'Ruth'], 1),
            ('What is the Christian day of worship?', ['Saturday', 'Friday', 'Sunday', 'Monday'], 2),
            ('Who betrayed Jesus?', ['Simon', 'Judas', 'Peter', 'John'], 1),
            ('Which book contains the life of Jesus?', ['Exodus', 'Genesis', 'Matthew', 'Psalms'], 2),
            ('What is the fruit of the Spirit?', ['Love', 'Hate', 'Greed', 'Anger'], 0),
            ('Who wrote many Psalms?', ['David', 'Solomon', 'Peter', 'Paul'], 0),
            ('What is forgiveness?', ['Holding anger', 'Letting go of hurt and wrongs', 'Making noise', 'Stealing'], 1),
            ('What does faith mean?', ['Trust in God', 'Doubt', 'Fear', 'Confusion'], 0),
            ('Who was king when Jesus was born?', ['Herod', 'Saul', 'Hezekiah', 'Nebuchadnezzar'], 0),
            ('Which is a gift from God?', ['Love', 'Greed', 'Hate', 'Fear'], 0),
            ('What is the role of a pastor?', ['To cook food', 'To lead worship and teach the Bible', 'To sell goods', 'To drive a bus'], 1),
            ('What is a psalm?', ['A song or poem to God', 'A meal', 'A house', 'A road'], 0),
            ('Which commandment says you shall not steal?', ['First', 'Seventh', 'Tenth', 'Fifth'], 1),
            ('What is the holy book of Christians?', ['Quran', 'Bible', 'Torah', 'Vedas'], 1),
        ]
    }
}

def render_badges(badges):
    return '\n'.join(f'    <span class="hero-badge">{b}</span>' for b in badges)

for fname, info in pages.items():
    path = Path(fname)
    if not path.exists():
        print('missing', fname)
        continue
    content = path.read_text(encoding='utf-8')
    content = content.replace('href="math.html"', 'href="maths.html"')
    content = re.sub(r'<title>.*?</title>', f'<title>{info["title"]}</title>', content)

    hero_block = ('<!-- ================= HERO ================= -->\n'
                  '<div class="math-hero">\n'
                  f'  <div class="hero-icon"><i class="{info["icon"]}"></i></div>\n'
                  f'  <h1>{info["heading"]}</h1>\n'
                  '  <p>Practice questions, objectives, and theory — all in one place.</p>\n'
                  '  <div class="hero-badges">\n'
                  f'{render_badges(info["badges"])}\n'
                  '  </div>\n'
                  '</div>\n\n'
                  '<!-- ================= MAIN CONTENT ================= -->')
    content, hero_count = re.subn(r'<!-- ================= HERO ================= -->.*?<!-- ================= MAIN CONTENT ================= -->', hero_block, content, flags=re.S)
    print(fname, 'hero', hero_count)

    content = re.sub(r'(<i class="bi bi-chevron-right"></i>\s*<span>).*?(</span>)', lambda m: m.group(1) + info['heading'] + m.group(2), content, count=1)
    content = content.replace('class="sidebar-link active"', 'class="sidebar-link"')
    content = content.replace(f' href="{info["active"]}"', f' class="sidebar-link active" href="{info["active"]}"', 1)

    theory_html = '<ul class="theory-list">\n'
    for idx, (q, a) in enumerate(info['theory'], start=1):
        theory_html += ('\n          <li class="theory-item">\n'
                        f'            <div class="theory-num">{idx}</div>\n'
                        '            <div class="theory-content">\n'
                        f'              <p class="theory-q">{q}</p>\n'
                        '              <p class="theory-ans">\n'
                        f'                {a}\n'
                        '              </p>\n'
                        '            </div>\n'
                        '          </li>\n')
    theory_html += '        </ul>'
    content, theory_count = re.subn(r'<ul class="theory-list">.*?</ul>', theory_html, content, flags=re.S)
    print(fname, 'theory', theory_count)

    q_lines = ['const questions = [']
    for q, opts, ans in info['questions']:
        opts_text = ', '.join(repr(o) for o in opts)
        q_lines.append(f'  {{ q: {repr(q)},')
        q_lines.append(f'    opts: [{opts_text}], ans: {ans} }},')
    q_lines.append('];')
    questions_block = '\n'.join(q_lines)
    content, q_count = re.subn(r'const questions = \[.*?\n\];', questions_block, content, flags=re.S)
    print(fname, 'questions', q_count)

    path.write_text(content, encoding='utf-8')
