EXTRA_WORDS = {}
#verbs and actions
EXTRA_WORDS.update({
    "khao": "eat", "piyo": "drink", "chalo": "let us go", "daudo": "run", "baitho": "sit",
    "khade ho jao": "stand up", "socho": "think", "samjho": "understand", "yaad rakho": "remember",
    "bhulo mat": "do not forget", "dhyan do": "pay attention", "intezaar karo": "wait",
    "jaldi karo": "hurry up", "dheere bolo": "speak slowly", "zor se bolo": "speak loudly",
    "chup ho jao": "be silent", "hans do": "laugh", "ro do": "cry", "muskurao": "smile",
    "gao": "sing", "nacho": "dance", "khelo": "play", "jeeto": "win", "haaro": "lose",
    "tairo": "swim", "chadho": "climb", "utro": "get down", "girao": "drop", "phenko": "throw",
    "pakdo": "catch", "kholo": "open", "todo": "break", "jodo": "join", "kaato": "cut",
    "silo": "sew", "dhoo": "wash", "saaf karo": "clean", "pochha lagao": "mop", "jhaadu lagao": "sweep",
    "pakao": "cook", "talo": "fry", "ubalo": "boil", "milao": "mix", "daalo": "put in",
    "nikalo": "take out", "bharo": "fill", "khali karo": "empty", "tolo": "weigh", "naapo": "measure",
    "ginti karo": "count", "jodo number": "add numbers", "ghatao": "subtract", "guna karo": "multiply",
    "bhaag do": "divide", "hisaab lagao": "calculate", "likh lo": "note down", "mita do": "erase",
    "chhapo": "print", "bhej do": "send it", "mangao": "order", "wapas karo": "return",
    "badlo": "change", "sudhaaro": "improve", "theek karo": "fix", "banao": "make", "gadho": "build",
    "sajao": "decorate", "rang do": "colour", "chitra banao": "draw", "photo kheencho": "take photo",
    "video banao": "record video", "record karo": "record", "band kar do": "turn off", "chalu kar do": "turn on",
    "restart karo": "restart", "update karo": "update", "refresh karo": "refresh", "login karo": "log in",
    "logout karo": "log out", "upload karo": "upload", "scan karo": "scan", "connect karo": "connect",
    "disconnect karo": "disconnect", "mute karo": "mute", "unmute karo": "unmute", "lock karo": "lock",
    "unlock karo": "unlock", "zoom karo": "zoom", "scroll karo": "scroll", "swipe karo": "swipe",
    "tap karo": "tap", "dabao": "press", "kheencho": "pull", "dhakelo": "push", "ghumao": "rotate",
    "palto": "flip", "modo": "turn", "seedha karo": "straighten", "chhupao": "hide", "dikhao": "show",
    "dhundh kar do": "find it", "mil gaya": "found", "kho gaya": "lost", "chori ho gaya": "stolen",
    "bachao": "save", "rakshaa karo": "protect", "madad karo": "help", "sahayata chahiye": "need help",
    "puchho": "ask", "jawab do": "reply", "samjhao": "explain", "bata do": "tell me", "kehna": "say",
    "sunna": "listen", "dekhna": "watch", "padhna": "read", "likhna": "write", "bolna": "speak",
    "chalna": "walk", "rukna": "stop", "sona": "sleep", "uthna": "wake up", "nahana": "bathe",
    "khaana": "eating", "peena": "drinking", "jaana": "going", "aana": "coming", "karna": "doing",
    "hona": "being", "dena": "giving", "lena": "taking", "milna": "meeting", "bhejna": "sending",
    "sikhna": "learning", "sikhana": "teaching", "kharidna": "buying", "bechna": "selling",
    "chahiye": "need", "chahta hoon": "i want", "pasand hai": "like", "pasand nahin": "dislike",
    "maloom hai": "know", "maloom nahin": "do not know", "yaad hai": "remember", "bhool gaya": "forgot",
    "samajh gaya": "understood", "samajh nahin aaya": "did not understand", "pata nahin": "do not know",
    "ho gaya": "done", "ho raha hai": "happening", "hone wala hai": "about to happen",
    "kar diya": "did it", "kar raha hoon": "doing it", "karunga": "will do", "karta hoon": "do",
    "ja raha hoon": "going", "aa raha hoon": "coming", "ruk jao": "stop", "thehro": "hold on",
})
#things, food and clothes
EXTRA_WORDS.update({
    "kitchen ka saman": "kitchen items", "chamach": "spoon", "kaanta": "fork", "chhuri": "knife",
    "thaali": "plate", "katori": "bowl", "gilaas": "glass", "pyaala": "cup", "botal": "bottle",
    "dhakkan": "lid", "tawa": "griddle", "kadhai": "wok", "patila": "pot", "cooker": "cooker",
    "chulha": "stove", "oven": "oven", "mixer": "mixer", "sil batta": "grinding stone",
    "namak": "salt", "cheeni": "sugar", "mirch": "chilli", "haldi": "turmeric", "jeera": "cumin",
    "dhaniya": "coriander", "adrak": "ginger", "lahsun": "garlic", "pyaaz": "onion", "tamatar": "tomato",
    "aloo": "potato", "gobhi": "cauliflower", "palak": "spinach", "matar": "peas", "gajar": "carrot",
    "mooli": "radish", "baingan": "brinjal", "bhindi": "okra", "lauki": "bottle gourd", "karela": "bitter gourd",
    "kheera": "cucumber", "nimbu": "lemon", "aam": "mango", "kela": "banana", "seb": "apple",
    "santra": "orange", "angoor": "grapes", "anaar": "pomegranate", "papita": "papaya", "tarbooz": "watermelon",
    "kharbooza": "muskmelon", "nariyal": "coconut", "amrood": "guava", "nashpati": "pear", "ananas": "pineapple",
    "dal": "lentils", "atta": "flour", "maida": "refined flour", "besan": "gram flour", "suji": "semolina",
    "poha": "flattened rice", "paratha": "stuffed flatbread", "puri": "fried bread", "dosa": "dosa",
    "idli": "idli", "samosa": "samosa", "pakoda": "fritters", "biryani": "biryani", "khichdi": "khichdi",
    "dahi": "curd", "makhan": "butter", "ghee": "ghee", "paneer": "cottage cheese", "lassi": "lassi",
    "shahad": "honey", "tel": "oil", "anda": "egg", "murgi": "chicken", "gosht": "meat", "biscuit": "biscuit",
    "mithai": "sweets", "chocolate": "chocolate", "icecream": "ice cream", "juice": "juice", "coffee": "coffee",
    "nashta": "breakfast", "dopahar ka khana": "lunch", "raat ka khana": "dinner", "bhojan": "meal",
    "kapde": "clothes", "kameez": "shirt", "pant": "trousers", "kurta": "kurta", "saree": "saree",
    "dupatta": "scarf", "jeans": "jeans", "t shirt": "t shirt", "jacket": "jacket", "sweater": "sweater",
    "topi": "cap", "pagdi": "turban", "juta": "shoe", "chappal": "slipper", "mauze": "socks",
    "belt": "belt", "ghadi": "watch", "chashma": "glasses", "anguthi": "ring", "haar": "necklace",
    "jhumka": "earring", "kangan": "bangle", "bag": "bag", "thaila": "bag", "purse": "purse",
    "chaabi": "key", "taala": "lock", "chhaata": "umbrella", "toothbrush": "toothbrush", "saabun": "soap",
    "shampoo": "shampoo", "tel lagao": "apply oil", "kangha": "comb", "aaina": "mirror", "tauliya": "towel",
    "chaadar": "bedsheet", "takiya": "pillow", "razai": "quilt", "kambal": "blanket", "gadda": "mattress",
    "almari": "cupboard", "sandook": "trunk", "shelf": "shelf", "sofa": "sofa", "palang": "cot",
    "parda": "curtain", "dari": "rug", "galicha": "carpet", "deewar": "wall", "farsh": "floor",
    "seedhi": "stairs", "balcony": "balcony", "aangan": "courtyard", "baagh": "garden", "gate": "gate",
    "doorbell": "doorbell", "nal": "tap", "tanki": "tank", "bucket": "bucket", "balti": "bucket",
    "mug": "mug", "jhaadu": "broom", "dustbin": "dustbin", "kooda": "garbage", "kachra": "trash",
    "mobile": "mobile", "phone": "phone", "charger": "charger", "earphone": "earphones", "speaker": "speaker",
    "laptop": "laptop", "computer": "computer", "keyboard": "keyboard", "mouse": "mouse", "screen": "screen",
    "printer": "printer", "router": "router", "remote": "remote", "cable": "cable", "plug": "plug",
    "switch": "switch", "bulb": "bulb", "tube light": "tube light", "inverter": "inverter", "meter": "meter",
    "cooler": "cooler", "heater": "heater", "washing machine": "washing machine", "geyser": "water heater",
    "iron": "iron", "pump": "pump", "cycle": "bicycle", "scooter": "scooter", "bike": "bike", "auto": "auto",
    "taxi": "taxi", "truck": "truck", "tractor": "tractor", "jahaaz": "ship", "naav": "boat", "hawai jahaaz": "aeroplane",
})
#jobs, study, places and sports
EXTRA_WORDS.update({
    "adhyapak": "teacher", "vidyarthi": "student", "vaidya": "doctor", "nurse": "nurse", "engineer": "engineer",
    "vakeel": "lawyer", "jaj": "judge", "sipahi": "soldier", "pulis wala": "policeman", "kisaan": "farmer",
    "mazdoor": "labourer", "darzi": "tailor", "nai": "barber", "dhobi": "washerman", "badhai": "carpenter",
    "lohar": "blacksmith", "sunar": "goldsmith", "kumhar": "potter", "mochi": "cobbler", "halwai": "sweet maker",
    "dukaandaar": "shopkeeper", "vyapari": "businessman", "driver": "driver", "pilot": "pilot", "chef": "chef",
    "waiter": "waiter", "manager": "manager", "clerk": "clerk", "accountant": "accountant", "patrakaar": "journalist",
    "lekhak": "writer", "kavi": "poet", "gayak": "singer", "kalakaar": "artist", "abhinetaa": "actor",
    "neta": "leader", "mantri": "minister", "sarkar": "government", "chunav": "election", "kanoon": "law",
    "adalat": "court", "thana": "police station", "jail": "jail", "sena": "army", "seema": "border",
    "school jao": "go to school", "college": "college", "vishwavidyalaya": "university", "kaksha": "classroom",
    "pustakalaya": "library", "padhne ka kamra": "study room", "blackboard": "blackboard", "chalk": "chalk",
    "pencil": "pencil", "rubber": "eraser", "scale": "ruler", "geometry box": "geometry box", "school bag": "school bag",
    "homework": "homework", "gruhkarya": "homework", "pariksha ka result": "exam result", "number": "marks",
    "pass": "pass", "fail": "fail", "topper": "topper", "syllabus": "syllabus", "vishay": "subject",
    "ganit": "maths", "vigyan": "science", "itihas": "history", "bhugol": "geography", "angrezi": "english",
    "hindi bhasha": "hindi language", "sanskrit": "sanskrit", "bhasha": "language", "shabd": "word", "vaakya": "sentence",
    "arth": "meaning", "ullekh": "mention", "kahani": "story", "kavita": "poem", "geet": "song",
    "bhajan": "devotional song", "film": "movie", "natak": "play", "sangeet": "music", "naach": "dance",
    "chitrakala": "painting", "khel": "game", "cricket": "cricket", "football": "football", "hockey": "hockey",
    "kabaddi": "kabaddi", "kushti": "wrestling", "badminton": "badminton", "tennis": "tennis", "chess": "chess",
    "carrom": "carrom", "ludo": "ludo", "patang": "kite", "gubbara": "balloon", "khilauna": "toy",
    "team": "team", "khiladi": "player", "match": "match", "score": "score", "wicket": "wicket",
    "chakka": "six", "chauka": "four", "inaam": "prize", "medal": "medal", "jeet": "victory",
    "parajay": "defeat", "mukabla": "competition", "abhyas": "practice", "kasrat": "exercise", "yoga": "yoga",
    "dhyan": "meditation", "sair": "walk", "daud": "run", "gym": "gym", "vajan": "weight",
    "lambai": "length", "chaudai": "width", "unchai": "height", "gehrai": "depth", "bhaar": "load",
    "gati": "speed", "doori": "distance", "kilometer": "kilometre", "meter naap": "metre", "centimeter": "centimetre",
    "kilo": "kilogram", "gram": "gram", "litre": "litre", "dozen": "dozen", "aadha": "half",
    "paun": "quarter", "dedh": "one and a half", "dhai": "two and a half", "sau": "hundred", "hazaar": "thousand",
    "lakh": "hundred thousand", "crore": "ten million", "pehla": "first", "doosra": "second", "teesra": "third",
    "aakhri": "last", "agla": "next", "pichla": "previous", "beech ka": "middle", "shuru": "start",
    "khatam": "end", "sheher ka naam": "city name", "mohalla": "neighbourhood", "chaurahaa": "crossroad", "pul": "bridge",
    "bazaar": "market", "mall": "mall", "cinema": "cinema", "park": "park", "maidan": "ground",
    "bank": "bank", "atm": "atm", "post office": "post office", "petrol pump": "petrol pump", "mandi": "wholesale market",
    "dharamshala": "rest house", "restaurant": "restaurant", "dhaba": "roadside eatery", "chai ki dukaan": "tea stall", "medical store": "pharmacy",
})
#describing words and everyday sentences
EXTRA_WORDS.update({
    "sundar": "beautiful", "badsurat": "ugly", "lamba": "tall", "chhota kad": "short", "mota": "fat",
    "patla": "thin", "taakatwar": "strong", "kamzor": "weak", "hoshiyaar": "clever", "bewakoof": "foolish",
    "imaandaar": "honest", "jhootha": "liar", "sacha": "true", "galat": "wrong", "sahi": "correct",
    "asaan": "easy", "mushkil": "difficult", "zaroori": "important", "bekaar": "useless", "kaam ka": "useful",
    "saaf": "clean", "ganda": "dirty", "geela": "wet", "sukha": "dry", "bhaari": "heavy",
    "halka": "light", "kadak": "hard", "naram": "soft", "chikna": "smooth", "khurdura": "rough",
    "teekha": "spicy", "meetha": "sweet", "khatta": "sour", "kadwa": "bitter", "namkeen": "salty",
    "swaadisht": "tasty", "bhookha": "hungry", "pyaasa": "thirsty", "thaka": "tired", "bimaar": "sick",
    "swasth": "healthy", "zinda": "alive", "mara hua": "dead", "jawan": "young", "boodha": "old person",
    "ameer": "rich", "gareeb": "poor", "khush kismat": "lucky", "badkismat": "unlucky", "akela": "alone",
    "saath": "together", "naraaz": "upset", "pareshaan": "worried", "hairan": "surprised", "sharminda": "ashamed",
    "garv": "proud", "jalan": "jealous", "bechain": "restless", "nirash": "disappointed", "umeed": "hope",
    "vishwas": "trust", "dhokha": "betrayal", "sapna": "dream", "yaad": "memory", "khayal": "thought",
    "ichchha": "wish", "koshish": "try", "mehnat": "hard work", "safalta": "success", "asafalta": "failure",
    "mauka": "chance", "samasya": "problem", "hal": "solution", "sawaal hal": "solve", "jaankari": "information",
    "suchna": "notice", "khabar dena": "inform", "salaah": "advice", "faisla": "decision", "vaada": "promise",
    "kasam": "oath", "galti": "mistake", "maafi": "forgiveness", "shukriya adaa": "thanks", "swagat": "welcome",
    "badhai ho": "congratulations", "shubh ratri": "good night", "shubh prabhat": "good morning", "shubh sandhya": "good evening",
    "janamdin mubarak": "happy birthday", "naya saal mubarak": "happy new year", "aapka din shubh ho": "have a good day",
    "kaise hain aap": "how are you", "main theek hoon": "i am fine", "aapka naam kya hai": "what is your name",
    "mera naam hai": "my name is", "aap kahan se hain": "where are you from", "main yahin ka hoon": "i am from here",
    "kitne baje": "what time", "aaj kaun sa din hai": "what day is today", "aaj ki tarikh": "today's date",
    "mausam kaisa hai": "how is the weather", "baarish hogi": "it will rain", "dhoop nikli hai": "it is sunny",
    "bahut thand hai": "it is very cold", "bahut garmi hai": "it is very hot", "andhera hai": "it is dark",
    "roshni karo": "turn on the light", "shor mat karo": "do not make noise", "dhire chalo": "go slowly",
    "mujhe bhookh lagi hai": "i am hungry", "mujhe pyaas lagi hai": "i am thirsty", "mujhe neend aa rahi hai": "i am sleepy",
    "mujhe dard ho raha hai": "i am in pain", "mujhe chakkar aa raha hai": "i feel dizzy", "doctor ko bulao": "call a doctor",
    "ambulance bulao": "call an ambulance", "police bulao": "call the police", "aag lag gayi": "fire",
    "mujhe raasta batao": "show me the way", "yahan se kitni door": "how far from here", "sabse paas": "nearest",
    "mujhe ghar jaana hai": "i want to go home", "mujhe kaam hai": "i have work", "mujhe der ho rahi hai": "i am getting late",
    "kal milte hain": "see you tomorrow", "phir milenge": "see you again", "dhyan rakhna": "take care",
    "mujhe nahin pata": "i do not know", "mujhe pata hai": "i know", "mujhe samajh nahin aaya": "i did not understand",
    "dobara bolo": "say it again", "thoda dheere bolo": "speak a little slowly", "angrezi mein bolo": "speak in english",
    "hindi mein bolo": "speak in hindi", "iska matlab kya hai": "what does this mean", "ise kaise kehte hain": "how do you say this",
})
#phone, internet and a few more commands, then the loader
EXTRA_WORDS.update({
    "app": "app", "website": "website", "link": "link", "browser": "browser", "tab": "tab",
    "history": "history", "bookmark": "bookmark", "password": "password", "username": "username", "otp": "otp",
    "account banao": "create account", "sign in": "sign in", "profile": "profile", "notification": "notification", "message aaya": "message received",
    "missed call": "missed call", "voicemail": "voicemail", "contact save karo": "save contact", "number dial karo": "dial number", "speaker on karo": "speaker on",
    "silent karo": "silent mode", "vibrate karo": "vibrate mode", "ringtone": "ringtone", "alarm band karo": "stop alarm", "timer lagao": "set timer",
    "stopwatch": "stopwatch", "calendar": "calendar", "reminder": "reminder", "note likho": "write a note", "diary": "diary",
    "calculator": "calculator", "torch": "torch", "flashlight": "flashlight", "hotspot on karo": "turn on hotspot", "data on karo": "turn on data",
    "data band karo": "turn off data", "location on karo": "turn on location", "gps": "gps", "map dikhao": "show map", "direction batao": "give directions",
    "brightness badhao": "increase brightness", "brightness kam karo": "decrease brightness", "dark mode": "dark mode", "wallpaper badlo": "change wallpaper", "font bada karo": "increase font",
    "storage": "storage", "memory": "memory", "file": "file", "folder": "folder", "photo dikhao": "show photo",
    "video chalao": "play video", "gaana badlo": "change song", "playlist": "playlist", "radio chalao": "play radio", "podcast": "podcast",
    "news sunao": "read the news", "cricket score batao": "tell cricket score", "share market": "share market", "petrol ka daam": "petrol price", "sone ka bhaav": "gold rate",
    "train ka time": "train timing", "flight status": "flight status", "ticket book karo": "book ticket", "cab bulao": "book a cab", "khana mangao": "order food",
    "recharge karo": "recharge", "bill bharo": "pay bill", "paise bhejo": "send money", "balance batao": "tell balance", "scan karke pay karo": "scan and pay",
    "translate karo": "translate", "hindi mein batao": "tell in hindi", "english mein batao": "tell in english", "spelling batao": "tell spelling", "shabd ka arth": "meaning of word",
    "joke sunao": "tell a joke", "kahani sunao": "tell a story", "gaana gao": "sing a song", "shayari sunao": "recite poetry", "paheli bujhao": "ask a riddle",
    "quiz khelo": "play quiz", "yaad dilana": "remind me", "subah uthana": "wake me up", "neend ka alarm": "sleep alarm", "mujhe jagao": "wake me",
})
#basics, colours, days, months, body and health
EXTRA_WORDS.update({
    "haan": "yes", "nahin": "no", "ji": "yes sir", "main": "i", "hum": "we", "tum": "you", "aap": "you formal",
    "yeh": "this", "woh": "that", "mera": "my", "tera": "your", "uska": "his or her", "hamara": "our",
    "yahan": "here", "wahan": "there", "kaun": "who", "kya": "what", "kab": "when", "kahan": "where",
    "kyon": "why", "kaise": "how", "kitna": "how much", "kaunsa": "which", "aur": "and", "ya": "or",
    "lekin": "but", "kyunki": "because", "agar": "if", "toh": "then", "bhi": "also", "sirf": "only",
    "bahut": "very", "thoda": "a little", "zyada": "more", "kam": "less", "sab": "all", "kuch": "some",
    "koi": "any", "hamesha": "always", "kabhi": "sometimes", "phir": "again", "abhi": "now", "jaldi": "quickly",
    "naam": "name", "ghar": "home", "paani": "water", "chai": "tea", "doodh": "milk", "roti": "bread",
    "chawal": "rice", "sabzi": "vegetable", "phal": "fruit", "dost": "friend", "maa": "mother", "pita": "father",
    "bhai": "brother", "behen": "sister", "bachcha": "child", "log": "people", "desh": "country", "shehar": "city",
    "ek": "one", "do": "two", "teen": "three", "chaar": "four", "paanch": "five", "chhe": "six",
    "saat": "seven", "aath": "eight", "nau": "nine", "das": "ten", "gyarah": "eleven", "barah": "twelve",
    "terah": "thirteen", "chaudah": "fourteen", "pandrah": "fifteen", "solah": "sixteen", "satrah": "seventeen",
    "atharah": "eighteen", "unnees": "nineteen", "bees": "twenty", "tees": "thirty", "chalis": "forty",
    "pachaas": "fifty", "sattar": "seventy", "assi": "eighty", "nabbe": "ninety", "shunya": "zero",
    "rang": "colour", "lal": "red", "neela": "blue", "hara": "green", "peela": "yellow", "kala": "black",
    "safed": "white", "narangi": "orange", "gulabi": "pink", "baingani": "purple", "bhura": "brown",
    "dhoosar": "grey", "sunehra": "golden", "rupahla": "silver", "aasmani": "sky blue", "jamuni": "violet",
    "gehra": "dark", "halka neela": "light blue", "gehra neela": "dark blue", "halka hara": "light green",
    "somvaar": "monday", "mangalvaar": "tuesday", "budhvaar": "wednesday", "guruvaar": "thursday",
    "shukravaar": "friday", "shanivaar": "saturday", "ravivaar": "sunday", "itwaar": "sunday",
    "kal": "yesterday or tomorrow", "aaj": "today", "parso": "day before yesterday or day after tomorrow",
    "din": "day", "hafta": "week", "mahina": "month", "saal": "year", "samay": "time", "subah": "morning",
    "dopahar": "afternoon", "shaam": "evening", "raat": "night", "aadhi raat": "midnight", "savera": "dawn",
    "janvari": "january", "farvari": "february", "march": "march", "april": "april", "mai": "may",
    "joon": "june", "julai": "july", "agast": "august", "sitambar": "september", "aktubar": "october",
    "navambar": "november", "disambar": "december", "chaitra": "chaitra month", "vaishakh": "vaishakh month",
    "jyeshth": "jyeshtha month", "aashadh": "ashadha month", "saavan": "shravan month", "bhaadon": "bhadrapada month",
    "aashwin": "ashwin month", "kaartik": "kartik month", "agahan": "agrahayana month", "paush": "paush month",
    "maagh": "magha month", "phaalgun": "phalguna month", "basant": "spring", "sardi": "winter",
    "garmi": "summer", "barsaat": "monsoon", "baarish": "rain", "hawa": "wind", "kohra": "fog", "dhoop": "sunshine",
    "sir": "head", "baal": "hair", "maatha": "forehead", "chehra": "face", "aankh": "eye", "palkein": "eyelashes",
    "bhaunh": "eyebrow", "naak": "nose", "kaan": "ear", "munh": "mouth", "hoth": "lip", "daant": "tooth",
    "jeebh": "tongue", "gala": "throat", "thodi": "chin", "gaal": "cheek", "gardan": "neck", "kandha": "shoulder",
    "baanh": "arm", "kohni": "elbow", "kalai": "wrist", "haath": "hand", "hatheli": "palm", "ungli": "finger",
    "angootha": "thumb", "nakhun": "nail", "chhaati": "chest", "pet": "stomach", "kamar": "waist", "peeth": "back",
    "pair": "leg", "jaangh": "thigh", "ghutna": "knee", "takhna": "ankle", "talva": "sole", "haddi": "bone",
    "maaspeshi": "muscle", "khoon": "blood", "nas": "vein", "tvacha": "skin", "dil": "heart", "fefde": "lungs",
    "jigar": "liver", "gurda": "kidney", "dimaag": "brain", "pasli": "rib", "reedh ki haddi": "spine", "saans": "breath",
    "sehat": "health", "bimaari": "illness", "bukhaar": "fever", "zukaam": "cold", "khansi": "cough", "ulti": "vomiting",
    "dast": "diarrhoea", "kabz": "constipation", "dard": "pain", "sar dard": "headache", "pet dard": "stomach ache",
    "daant dard": "toothache", "kamar dard": "back pain", "chakkar": "dizziness", "kamzori": "weakness", "thakaan": "fatigue",
    "sujan": "swelling", "chot": "injury", "ghaav": "wound", "khoon behna": "bleeding", "saans phoolna": "breathlessness",
    "allergy": "allergy", "infection": "infection", "madhumeh": "diabetes", "raktchaap": "blood pressure", "dil ka daura": "heart attack",
    "dawai": "medicine", "goli": "tablet", "sirup": "syrup", "injection": "injection", "marham": "ointment", "patti": "bandage",
    "thermometer": "thermometer", "jaanch": "test", "report dikhao": "show report", "operation": "surgery", "doctor": "doctor",
    "aspataal": "hospital", "clinic": "clinic", "emergency": "emergency", "ambulance": "ambulance", "aaram": "rest",
    "parhej": "diet restriction", "khuraak": "dose", "vitamin": "vitamin", "tika": "vaccine", "safai": "hygiene",
})
#counting and maths
EXTRA_WORDS.update({
    "chhah": "six", "ikkees": "twenty one", "baais": "twenty two", "teis": "twenty three", "chaubees": "twenty four",
    "pachchees": "twenty five", "chhabbees": "twenty six", "sattaais": "twenty seven", "atthaais": "twenty eight",
    "untees": "twenty nine", "ikatees": "thirty one", "battees": "thirty two", "taintees": "thirty three",
    "chauntees": "thirty four", "paintees": "thirty five", "chhattees": "thirty six", "saintees": "thirty seven",
    "adtees": "thirty eight", "untaalees": "thirty nine", "iktaalees": "forty one", "bayaalees": "forty two",
    "tentaalees": "forty three", "chauntaalees": "forty four", "paintaalees": "forty five", "chhiyaalees": "forty six",
    "saintaalees": "forty seven", "adtaalees": "forty eight", "unchaas": "forty nine", "ikyaavan": "fifty one",
    "baavan": "fifty two", "tirpan": "fifty three", "chauvan": "fifty four", "pachpan": "fifty five",
    "chhappan": "fifty six", "sattaavan": "fifty seven", "atthaavan": "fifty eight", "unsath": "fifty nine",
    "iksath": "sixty one", "baasath": "sixty two", "tirsath": "sixty three", "chausath": "sixty four",
    "painsath": "sixty five", "chhiyaasath": "sixty six", "sadsath": "sixty seven", "adsath": "sixty eight",
    "unhattar": "sixty nine", "ikhattar": "seventy one", "bahattar": "seventy two", "tihattar": "seventy three",
    "chauhattar": "seventy four", "pachhattar": "seventy five", "chhihattar": "seventy six", "satattar": "seventy seven",
    "athattar": "seventy eight", "unyaasi": "seventy nine", "ikyaasi": "eighty one", "bayaasi": "eighty two",
    "tiraasi": "eighty three", "chauraasi": "eighty four", "pachaasi": "eighty five", "chhiyaasi": "eighty six",
    "sattaasi": "eighty seven", "atthaasi": "eighty eight", "navaasi": "eighty nine", "ikyaanave": "ninety one",
    "baanave": "ninety two", "tiraanave": "ninety three", "chauraanave": "ninety four", "pachaanave": "ninety five",
    "chhiyaanave": "ninety six", "sattaanave": "ninety seven", "atthaanave": "ninety eight", "ninyaanave": "ninety nine",
    "ginti": "counting", "ginti sunao": "recite counting", "ek se das tak ginti": "count one to ten", "sankhya": "number",
    "ank": "digit", "visham sankhya": "odd number", "sam sankhya": "even number", "jod": "addition", "ghatav": "subtraction",
    "guna": "multiplication", "bhaag": "division", "barabar": "equal", "barabar hai": "equals", "plus": "plus",
    "minus": "minus", "kul": "total", "shesh": "remainder", "pratishat": "percent", "bhinn": "fraction",
    "dashamlav": "decimal", "varg": "square", "ghan": "cube", "vargmool": "square root", "ghaat": "power",
    "dugna": "double", "tigna": "triple", "chauthai": "one fourth", "tihai": "one third", "adhik": "more than",
    "kam se kam": "at least", "zyada se zyada": "at most", "ausat": "average", "kshetrafal": "area", "parimiti": "perimeter",
    "aayatan": "volume", "vyas": "diameter", "trijya": "radius", "kon": "angle", "tribhuj": "triangle",
    "vritt": "circle", "aayat": "rectangle", "chaturbhuj": "quadrilateral", "rekha": "line", "bindu": "point",
    "samantar": "parallel", "ganit ka sawaal": "maths question", "hisaab": "calculation", "jawaab kitna aaya": "what is the answer",
})

import json
import os

try:
    from android.storage import app_storage_path
    _BASE = app_storage_path()
except ImportError:
    _BASE = "."
LEARNED_FILE = os.path.join(_BASE, "learned_words.json")

HINDI_TO_ENGLISH = EXTRA_WORDS
ENGLISH_TO_HINDI = {}
for _h, _e in HINDI_TO_ENGLISH.items():
    ENGLISH_TO_HINDI.setdefault(_e, _h)


def _load_learned():
    if os.path.exists(LEARNED_FILE):
        try:
            with open(LEARNED_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            pass
    return {"hi_to_en": {}, "en_to_hi": {}}


def _save_learned():
    with open(LEARNED_FILE, "w", encoding="utf-8") as f:
        json.dump(LEARNED, f, ensure_ascii=False, indent=2)


LEARNED = _load_learned()
HINDI_TO_ENGLISH.update(LEARNED["hi_to_en"])
ENGLISH_TO_HINDI.update(LEARNED["en_to_hi"])


def learn_word(word, ask_gemini):
    """Look the word up. If it is new, ask Gemini and save both directions."""
    word = word.lower().strip()
    if word in HINDI_TO_ENGLISH:
        return HINDI_TO_ENGLISH[word]
    if word in ENGLISH_TO_HINDI:
        return ENGLISH_TO_HINDI[word]
    prompt = (
        "If this word is Hindi written in English letters, reply as: "
        "hindi_word = english meaning. If it is English, reply as: "
        "hindi_word_in_english_letters = english_word. One line only. Word: " + word
    )
    reply = ask_gemini(prompt).strip().lower()
    if "=" not in reply or len(reply) > 80:
        return word
    hindi, english = [p.strip() for p in reply.split("=", 1)]
    if not hindi or not english:
        return word
    HINDI_TO_ENGLISH[hindi] = english
    ENGLISH_TO_HINDI[english] = hindi
    LEARNED["hi_to_en"][hindi] = english
    LEARNED["en_to_hi"][english] = hindi
    _save_learned()
    return english if word == hindi else hindi


def translate_command(text, ask_gemini=None):
    """Hindi in English letters to English. Longest phrase first, then single words."""
    words = text.lower().split()
    out = []
    i = 0
    while i < len(words):
        for size in (4, 3, 2, 1):
            chunk = " ".join(words[i:i + size])
            if chunk in HINDI_TO_ENGLISH:
                out.append(HINDI_TO_ENGLISH[chunk])
                i += size
                break
        else:
            word = words[i]
            out.append(learn_word(word, ask_gemini) if ask_gemini else word)
            i += 1
    return " ".join(out)
