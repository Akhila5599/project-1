from flask import Flask, render_template, jsonify, request

app = Flask(__name__)

# Recipe data for all masterclasses
home_items = [{"name": "Garlic Bread", "time": "15m"}, {"name": "Hakka Noodles", "time": "20m"}, {"name": "Veg Manchurian", "time": "45m"}, {"name": "Margherita Pizza", "time": "30m"}, {"name": "Avocado Toast", "time": "5m"}, {"name": "Paneer Tikka", "time": "35m"}]
indian_items = [{"name": "Butter Paneer", "time": "30m"}, {"name": "Dal Tadka", "time": "20m"}, {"name": "Aloo Gobi", "time": "25m"}, {"name": "Chana Masala", "time": "35m"}, {"name": "Palak Paneer", "time": "30m"}, {"name": "Vegetable Biryani", "time": "45m"}]
chinese_items = [{"name": "Veg Spring Rolls", "time": "40m"}, {"name": "Kung Pao Tofu", "time": "25m"}, {"name": "Veg Fried Rice", "time": "20m"}, {"name": "Honey Chilli Potato", "time": "30m"}, {"name": "Veg Dim Sums", "time": "45m"}, {"name": "Stir Fry Greens", "time": "15m"}]
mexican_items = [{"name": "Veggie Tacos", "time": "20m"}, {"name": "Cheese Quesadillas", "time": "15m"}, {"name": "Bean Enchiladas", "time": "35m"}, {"name": "Mexican Rice", "time": "25m"}, {"name": "Loaded Nachos", "time": "10m"}, {"name": "Veggie Burritos", "time": "30m"}]
italian_items = [{"name": "Penne Arrabbiata", "time": "20m"}, {"name": "Creamy Risotto", "time": "35m"}, {"name": "Pesto Gnocchi", "time": "25m"}, {"name": "Veggie Lasagna", "time": "50m"}, {"name": "Bruschetta", "time": "15m"}, {"name": "Mushroom Ravioli", "time": "40m"}]
french_items = [{"name": "Ratatouille", "time": "50m"}, {"name": "Quiche Florentine", "time": "45m"}, {"name": "French Onion Soup", "time": "40m"}, {"name": "Veggie Galette", "time": "35m"}, {"name": "Cheese Soufflé", "time": "30m"}, {"name": "Herb Crepes", "time": "20m"}]

@app.route('/')
def index(): 
    return render_template('index.html')

@app.route('/api/<cuisine>')
def get_cuisine(cuisine):
    data = {"home": home_items, "indian": indian_items, "chinese": chinese_items, 
            "mexican": mexican_items, "italian": italian_items, "french": french_items}
    return jsonify(data.get(cuisine, home_items))

@app.route('/api/search')
def search_recipe():
    query = request.args.get('q', '').lower()
    
    # --- New Recipe: Bruschetta ---
    if "bruschetta" in query:
        return jsonify({
            "name": "Bruschetta",
            "ingredients": [
                "1 bread loaf or baguette (slices)", 
                "2 tomatoes (small cubes)", 
                "2 tbsp onion (finely chopped)", 
                "1 tsp garlic (chopped)", 
                "1 tbsp olive oil or butter", 
                "Salt + pepper", 
                "Oregano/mixed herbs", 
                "Coriander or basil leaves", 
                "Cheese (optional)"
            ],
            "pro_tip": "Use crispy bread (not soft). Cut tomatoes small (easy to eat). Add topping just before serving (no soggy bread). Drizzle olive oil for extra flavor. Crunchy outside, juicy inside, super tasty snack! 🍅🍞",
            "process": [
                "Toast bread slices till crispy", 
                "In bowl, mix tomato + onion + garlic", 
                "Add salt + pepper + herbs + oil", 
                "Put 1 spoon topping on each toast", 
                "Add cheese if you like", 
                "Serve immediately", 
                "Done! Fresh bruschetta ready 😄"
            ],
            "cleanup": "Wipe the cutting board immediately to prevent tomato juice from staining!"
        })

    # --- New Recipe: Veggie Lasagna ---
    if "veggie lasagna" in query or "lasagna" in query:
        return jsonify({
            "name": "Veggie Lasagna",
            "ingredients": ["6–8 lasagna sheets", "1 cup mixed veggies (carrot, capsicum, corn, beans)", "1 cup tomato pasta sauce", "1 cup white sauce or milk cream", "1½ cups grated cheese", "1 tbsp oil or butter", "1 tsp garlic (chopped)", "Salt + pepper", "Oregano/herbs"],
            "pro_tip": "Don’t overcook sheets (they break). Add more cheese on top for golden crust. Rest 5 mins before cutting. Make thin layers for better taste. Soft, cheesy, and super delicious comfort food! 🍝🧀",
            "process": ["Boil lasagna sheets till soft, keep aside", "Heat oil, cook garlic + veggies 3 mins", "Add salt + pepper + herbs", "In tray: spread sauce first", "Add sheets → veggies → white sauce → cheese", "Repeat layers", "Top with lots of cheese", "Bake 10–15 mins till cheese melts", "Done! Cheesy veggie lasagna ready 😄"],
            "cleanup": "Soak the lasagna tray immediately to make cleaning the baked cheese and starch much easier!"
        })

    # --- Existing Recipe: Pesto Gnocchi ---
    if "pesto gnocchi" in query or "gnocchi" in query:
        return jsonify({
            "name": "Pesto Gnocchi",
            "ingredients": ["1 cup gnocchi (store-bought or homemade)", "2 tbsp pesto sauce", "1 tbsp butter or olive oil", "2 tbsp grated cheese (parmesan/mozzarella)", "Salt + pepper", "Chilli flakes (optional)"],
            "pro_tip": "Don’t overcook (gnocchi gets mushy). Toss gently (they are soft). Add little pasta water for extra creaminess. Extra cheese makes it super tasty. Soft, herby, and melt-in-mouth delicious! 🌿 potatoes",
            "process": ["Boil water + salt in pot", "Add gnocchi, cook till they float (2–3 mins)", "Drain water", "Heat butter in pan", "Add pesto sauce", "Add gnocchi, toss gently", "Sprinkle cheese and serve hot", "Done! Yummy pesto gnocchi ready 😄"],
            "cleanup": "Clean the pesto residue from the pan immediately to prevent the herbs from drying and staining!"
        })

    # --- Existing Recipe: Creamy Risotto ---
    if "creamy risotto" in query or "risotto" in query:
        return jsonify({
            "name": "Creamy Risotto",
            "ingredients": ["1 cup rice (short grain or regular rice)", "2 tbsp butter or oil", "1 small onion (finely chopped)", "1 tsp garlic (chopped)", "3 cups warm water or veg stock", "½ cup milk or cream", "½ cup grated cheese", "Salt + pepper", "Oregano/herbs (optional)"],
            "pro_tip": "Add water slowly (not all at once). Keep stirring for creamy texture. Don’t overcook (should be soft, not mushy). Add extra cheese for super creaminess. Warm, cheesy, and super comforting dish! 🍚🧀",
            "process": ["Heat butter in pan", "Add onion + garlic, cook soft", "Add rice, fry 1–2 mins", "Add warm water/stock little by little", "Stir slowly till rice absorbs water", "Repeat till rice soft and creamy", "Add milk + cheese, mix well", "Done! Creamy risotto ready 😄"],
            "cleanup": "Soak the pan immediately to prevent the creamy rice from sticking and hardening!"
        })

    # --- Existing Recipe: Penne Arrabbiata ---
    if "penne arrabbiata" in query or "pasta" in query:
        return jsonify({
            "name": "Penne Arrabbiata",
            "ingredients": ["1 cup penne pasta", "2 cups water (for boiling)", "1 cup tomato puree/sauce", "1 tbsp garlic (chopped)", "2 tbsp oil or olive oil", "1 tsp chilli flakes", "Salt", "½ tsp oregano or mixed herbs", "Cheese (optional)"],
            "pro_tip": "Don’t overcook pasta (keep slightly firm). Save little pasta water to thin sauce if needed. Add extra chilli for more spice. Toss pasta well so sauce coats fully. Tangy, spicy, and super yummy pasta! 🍝",
            "process": ["Boil water + salt, cook pasta till soft", "Drain water and keep pasta aside", "Heat oil, add garlic + chilli flakes", "Add tomato sauce + salt + herbs", "Cook till thick and saucy", "Add pasta, mix well", "Sprinkle cheese and serve hot", "Done! Spicy penne arrabbiata ready 😄"],
            "cleanup": "Clean the pot immediately to prevent pasta starch from sticking!"
        })


    # --- Existing Recipe: Stir Fry Greens ---
    if "stir fry greens" in query or "greens" in query:
        return jsonify({
            "name": "Stir Fry Greens",
            "ingredients": ["2 cups mixed greens (spinach, beans, broccoli, capsicum)", "1 tsp garlic (chopped)", "2 tbsp oil", "1 tbsp soy sauce", "Salt + pepper", "Chilli flakes (optional)"],
            "pro_tip": "Cut veggies small (cook fast). Cook on high flame only. Don’t overcook (keep bright green & crunchy). Add lemon for extra taste. Healthy, colorful, and super quick snack! 🥬",
            "process": ["Heat oil in pan/wok", "Add garlic, fry few seconds", "Add all greens", "Cook on high flame 2–3 mins", "Add soy sauce + salt + pepper", "Toss quickly and turn off", "Done! Fresh stir fry greens ready 😄"],
            "cleanup": "Clean the wok immediately so the greens don't stick or stain!"
        })

    # --- Existing Recipe: Veg Dim Sums ---
    if "veg dim sums" in query or "dim sum" in query or "momo" in query:
        return jsonify({
            "name": "Veg Dim Sums",
            "ingredients": ["1 cup maida (all-purpose flour)", "Pinch salt", "Water", "1 cup cabbage (finely chopped)", "1 carrot (grated)", "2 tbsp capsicum", "1 tsp garlic (chopped)", "Salt + pepper", "1 tsp soy sauce", "1 tbsp oil"],
            "pro_tip": "Chop veggies very small. Roll thin wrappers (taste better). Don’t overfill (will open). Steam only, don’t boil. Serve hot with red chilli sauce. Soft outside, juicy inside, super yummy snack! dumplings",
            "process": ["Mix maida + salt + water -> soft dough, rest 10 mins", "Heat oil, cook garlic + veggies 2–3 mins", "Add salt + pepper + soy sauce", "Roll small thin circles from dough", "Put 1 spoon filling in center", "Fold and seal like half-moon", "Steam 8–10 mins till soft", "Done! Hot veg dim sums ready 😄"],
            "cleanup": "Wipe the steamer basket immediately to prevent dough from hardening!"
        })

    # --- Existing Recipe: Honey Chilli Potato ---
    if "honey chilli potato" in query or "chilli potato" in query:
        return jsonify({
            "name": "Honey Chilli Potato",
            "ingredients": ["2 big potatoes (thin strips like fries)", "2 tbsp cornflour", "Salt", "Oil for frying", "1 tbsp oil (sauce)", "1 tsp garlic (chopped)", "2 tbsp ketchup", "1 tbsp honey", "1 tsp chilli sauce", "1 tsp soy sauce", "1 tsp sesame seeds (optional)"],
            "pro_tip": "Cut thin fries for extra crispiness. Fry twice for super crunch. Add sauce only before serving. Sprinkle sesame seeds for restaurant style. Crispy outside, sticky inside, super yummy snack! 🍯🌶️",
            "process": ["Cut potatoes into thin strips", "Mix with cornflour + salt", "Fry till golden and crispy", "Heat oil, add garlic", "Add ketchup + honey + chilli sauce + soy sauce", "Cook till sticky", "Add fried potatoes, toss well", "Done! Sweet & spicy honey chilli potato ready 😄"],
            "cleanup": "Clean the sticky honey residue from the pan while it is still warm!"
        })

    # --- Existing Recipe: Veg Fried Rice ---
    if "veg fried rice" in query or "fried rice" in query:
        return jsonify({
            "name": "Veg Fried Rice",
            "ingredients": ["2 cups cooked rice (cold rice works best)", "½ cup carrot (chopped)", "½ cup beans/peas", "¼ cup capsicum", "2 tbsp spring onion", "1 tsp garlic (chopped)", "2 tbsp oil", "1 tbsp soy sauce", "Salt + pepper"],
            "pro_tip": "Use cold rice (not sticky). Cook on high flame for smoky taste. Don’t overmix (rice breaks). Add little butter for extra flavor. Fast, tasty, and perfect anytime meal! 🍚 ✨",
            "process": ["Heat oil in big pan/wok", "Add garlic, fry few seconds", "Add veggies, cook 2–3 mins (keep crunchy)", "Add rice, mix gently", "Add soy sauce + salt + pepper", "Toss well on high flame", "Add spring onion and serve. Done! Hot veg fried rice ready 😄"],
            "cleanup": "Wipe the wok while it's still warm to prevent rice from sticking!"
        })

    # --- Existing Recipe: Kung Pao Tofu ---
    if "kung pao tofu" in query:
        return jsonify({
            "name": "Kung Pao Tofu",
            "ingredients": ["200g firm tofu (cubes)", "½ cup capsicum (chunks)", "½ cup onion (chunks)", "2 tbsp peanuts (roasted)", "1 tsp garlic (chopped)", "2 tbsp oil", "1 tbsp soy sauce", "1 tbsp ketchup", "1 tsp chilli sauce", "1 tsp vinegar/lemon", "1 tsp cornflour + water (slurry)"],
            "pro_tip": "Use firm tofu (won’t break). Fry tofu first for crispiness. Don’t overcook veggies. Add peanuts at last for crunch. Best with fried rice or noodles. Sweet, spicy, and super yummy! 🥢 ✨",
            "process": ["Fry tofu cubes till golden and crispy, keep aside.", "Heat oil, add garlic.", "Add onion + capsicum, cook 2 mins (keep crunchy).", "Add all sauce ingredients and mix well.", "Wait until sauce becomes thick and shiny.", "Add fried tofu + peanuts, toss gently.", "Done! Tasty kung pao tofu ready 😄"],
            "cleanup": "Wipe the soy sauce drips immediately to prevent dark stains on your counter!"
        })

    # --- Existing Recipe: Veg Spring Rolls ---
    if "veg spring rolls" in query or "spring roll" in query:
        return jsonify({
            "name": "Veg Spring Rolls",
            "ingredients": ["Spring roll sheets", "1 cup cabbage (shredded)", "1 carrot (thin strips)", "2 tbsp capsicum (sliced)", "1 tsp garlic (chopped)", "1 tbsp soy sauce", "Salt + pepper", "1 tbsp cornflour + water (paste for sealing)", "Oil for frying"],
            "pro_tip": "Don’t overcook veggies (stay crispy). Roll tight so filling doesn’t come out. Fry on medium flame only. Serve hot with ketchup or chilli sauce. Crispy outside, tasty inside – super yummy snack! ✨",
            "process": ["Heat little oil, add garlic.", "Add veggies, cook 2–3 mins (keep crunchy).", "Add soy sauce + salt + pepper.", "Place filling on sheet.", "Fold sides and roll tightly.", "Seal edge with cornflour paste.", "Fry till golden and crispy.", "Done! Crunchy spring rolls ready 😄"],
            "cleanup": "Wipe the oil splatters from the stove while it's still slightly warm!"
        })

    if "margherita pizza" in query:
        return jsonify({
            "name": "Margherita Pizza",
            "ingredients": ["1 pizza base", "3 tbsp pizza sauce (or ketchup)", "1 cup mozzarella cheese (grated)", "2 tbsp butter or olive oil", "Oregano + chilli flakes", "Few basil/coriander leaves (optional)"],
            "pro_tip": "Don’t add too much sauce (pizza gets soggy) and eat hot for stretchy cheese fun! ✨",
            "process": ["Preheat oven to 180°C (or prep a pan with a lid).", "Place pizza base on tray and spread sauce evenly.", "Add lots of cheese and sprinkle oregano + chilli flakes.", "Bake 8–10 mins till cheese melts.", "Cut and serve hot! 😄"],
            "cleanup": "Clean the pizza cutter immediately while the cheese is still soft!"
        })

    if "veg manchurian" in query:
        return jsonify({
            "name": "Veg Manchurian",
            "ingredients": ["1 cup cabbage (finely chopped)", "1 carrot (grated)", "2 tbsp capsicum (chopped)", "3 tbsp maida", "2 tbsp cornflour", "Salt + pepper", "Oil for frying", "1 tbsp oil (sauce)", "1 tsp garlic (chopped)", "1 tbsp soy sauce", "1 tbsp ketchup", "1 tsp chilli sauce", "1 cup water", "1 tsp cornflour + water (slurry)"],
            "pro_tip": "Chop veggies very small so balls won’t break! Fry on medium flame. ✨",
            "process": ["Mix all veggies + maida + cornflour + salt.", "Make small balls with hands.", "Fry till golden and crispy.", "Heat oil, add garlic, sauté.", "Add soy sauce + ketchup + chilli sauce + water.", "Add cornflour slurry until sauce becomes thick.", "Add fried balls, mix gently. Done! 😄"],
            "cleanup": "Clean the veggie grater immediately to prevent sticking!"
        })

    if "garlic bread" in query:
        return jsonify({
            "name": "Garlic Bread",
            "ingredients": ["1 bread loaf", "4 tbsp soft butter", "3–4 garlic cloves", "2 tbsp coriander", "Salt + pepper", "Chilli flakes", "Cheese"],
            "pro_tip": "Use soft butter for easy spreading and eat hot! ✨",
            "process": ["Preheat oven to 180°C.", "Mix butter, garlic, coriander, salt, and pepper.", "Cut bread into slices.", "Spread garlic butter on each slice.", "Add cheese if you like.", "Bake 8–10 mins till golden."],
            "cleanup": "Wipe down the butter spills!"
        })
    
    if "hakka noodles" in query:
        return jsonify({
            "name": "Hakka Noodles",
            "ingredients": ["1 pack Hakka noodles (boiled)", "1 cup shredded cabbage", "1 sliced carrot", "1 sliced capsicum", "1 tbsp chopped garlic", "2 spring onions", "2 tbsp Soy sauce", "1 tbsp Vinegar", "1 tsp Chili sauce", "Salt & pepper", "2 tbsp oil"],
            "pro_tip": "The 'Cold Shower': Rinse noodles in cold water immediately after boiling! ✨",
            "process": ["Boil noodles until just soft, rinse with cold water and a drop of oil.", "Heat oil in a big pan. Add garlic and white parts of spring onion.", "Stir-fry cabbage, carrots, and capsicum on high heat.", "Add boiled noodles and all sauces.", "Toss everything quickly until coated.", "Garnish with green spring onion tops."],
            "cleanup": "Clean the wok while it's still warm!"
        })

    if "avocado toast" in query:
        return jsonify({
            "name": "Avocado Toast",
            "ingredients": ["2 bread slices", "1 ripe avocado", "Salt", "Pepper", "Few drops lemon juice", "Chilli flakes (optional)", "Butter or olive oil"],
            "pro_tip": "Use soft ripe avocado (easy to mash). Add lemon so it stays green. Eat immediately (best fresh). Add egg/cheese/tomato for extra taste. Healthy, quick, and yummy snack in 5 minutes! ✨",
            "process": ["Toast bread till crispy.", "Cut avocado, remove seed.", "Scoop inside and mash with fork.", "Add salt + pepper + lemon, mix.", "Spread on toast.", "Sprinkle chilli flakes.", "Done! Creamy avocado toast ready 😄"],
            "cleanup": "Rinse the mash bowl immediately before the avocado dries!"
        })

    if "paneer tikka" in query:
        return jsonify({
            "name": "Paneer Tikka",
            "ingredients": ["200g paneer (cubes)", "1 capsicum (chunks)", "1 onion (chunks)", "½ cup curd (thick yogurt)", "1 tsp ginger-garlic paste", "1 tsp chilli powder", "½ tsp turmeric", "1 tsp garam masala", "Salt", "1 tbsp oil or butter", "Lemon juice"],
            "pro_tip": "Use thick curd. Don’t stir too hard (paneer breaks). Cook on medium flame. Little burnt edges = more smoky taste. Add butter at end for extra flavor! ✨",
            "process": ["Mix curd + all spices + salt to make a thick paste.", "Add paneer + veggies, coat well.", "Rest 10–15 mins for better taste.", "Put on skewers or toothpicks.", "Cook on pan/oven till golden spots appear.", "Squeeze lemon and serve hot! 😄"],
            "cleanup": "Soak the skewers or pan immediately to make cleaning easy!"
        })

    if "butter paneer" in query:
        return jsonify({
            "name": "Butter Paneer",
            "ingredients": ["200g paneer (cubes)", "2 tomatoes (paste)", "1 onion (paste)", "2 tbsp butter", "2 tbsp fresh cream", "1 tsp ginger-garlic paste", "1 tsp chilli powder", "½ tsp turmeric", "1 tsp garam masala", "Salt", "1 cup water"],
            "pro_tip": "Don’t cook paneer too long (it gets hard). More butter + cream = richer taste. Add a little sugar if the gravy tastes too sour! ✨",
            "process": ["Heat butter in a pan.", "Add ginger-garlic and onion paste, cook until soft.", "Add tomato paste, spices, and salt.", "Cook until the mixture becomes thick and buttery.", "Add water to create the gravy.", "Add paneer cubes and cook for 3–4 mins.", "Add cream and mix gently. Done! 😄"],
            "cleanup": "Wash the cream bowl quickly before it dries up!"
        })

    if "dal tadka" in query:
        return jsonify({
            "name": "Dal Tadka",
            "ingredients": ["1 cup toor dal (or moong dal)", "3 cups water", "1 onion (chopped)", "1 tomato (chopped)", "1 tsp ginger-garlic", "2 tbsp ghee or oil", "1 tsp cumin seeds", "2 dry red chillies", "½ tsp turmeric", "1 tsp chilli powder", "Salt", "Coriander leaves"],
            "pro_tip": "Mash dal well for creamy texture. Use ghee for better taste. Add tadka at last for nice aroma. Tastes best with rice or roti! ✨",
            "process": ["Wash dal 2–3 times.", "Cook with water + turmeric till soft (pressure cook 3 whistles).", "Mash dal lightly.", "Heat ghee, add cumin + red chilli + garlic.", "Add onion + tomato, cook soft.", "Add spices + salt.", "Pour this tadka into dal and mix. Done! Warm dal tadka ready 😄"],
            "cleanup": "Rinse the pressure cooker immediately to prevent dal from sticking!"
        })

    if "aloo gobi" in query:
        return jsonify({
            "name": "Aloo Gobi",
            "ingredients": ["2 potatoes (cubes)", "2 cups cauliflower florets", "1 onion (chopped)", "1 tomato (chopped)", "2 tbsp oil", "1 tsp cumin seeds", "½ tsp turmeric", "1 tsp chilli powder", "1 tsp garam masala", "Salt", "Coriander leaves"],
            "pro_tip": "Cut veggies small (cook faster). Don’t add too much water. Cook covered for soft, open for crispy. Tastes best with roti or rice. Simple, healthy, and super yummy! ✨",
            "process": ["Heat oil, add cumin.", "Add onion, cook till soft.", "Add tomato + spices + salt.", "Add potato + gobi, mix well.", "Cover and cook 10–12 mins (stir sometimes).", "Cook till soft and slightly crispy.", "Add coriander and serve. Done! Tasty aloo gobi ready 😄"],
            "cleanup": "Clean the pan immediately after serving to avoid dried spices!"
        })

    if "chana masala" in query:
        return jsonify({
            "name": "Chana Masala",
            "ingredients": ["1 cup chickpeas (soaked overnight or boiled)", "1 onion (chopped)", "1 tomato (chopped or paste)", "2 tbsp oil", "1 tsp ginger-garlic paste", "½ tsp turmeric", "1 tsp chilli powder", "1 tsp chana/garam masala", "Salt", "1 cup water", "Coriander leaves"],
            "pro_tip": "Soak chickpeas overnight (cook faster). Mash some chanas for thick gravy. Add little butter for extra taste. Tastes best with rice, roti, or poori. Simple, filling, and super yummy meal! ✨",
            "process": ["Cook chickpeas till soft (pressure cook 4–5 whistles).", "Heat oil, add onion, cook till golden.", "Add ginger-garlic + tomato, cook soft.", "Add spices + salt.", "Add chickpeas + water.", "Cook 5–7 mins till thick gravy.", "Mash few chanas for creamy texture. Done! Hot chana masala ready 😄"],
            "cleanup": "Rinse the cooking pot immediately to prevent the thick gravy from drying!"
        })

    if "palak paneer" in query:
        return jsonify({
            "name": "Palak Paneer",
            "ingredients": ["2 cups spinach (palak)", "200g paneer (cubes)", "1 onion (chopped)", "1 tomato (chopped)", "1 tsp ginger-garlic paste", "2 tbsp oil or butter", "½ tsp turmeric", "1 tsp chilli powder", "1 tsp garam masala", "Salt", "2 tbsp cream (optional)"],
            "pro_tip": "Don’t overcook spinach (keeps green color). Fry paneer lightly for better taste. Add cream for extra creamy texture. Tastes best with roti or naan. Healthy, soft, and super yummy! 🥬🧀 ✨",
            "process": ["Boil spinach 2 mins, cool, grind to paste", "Heat oil, cook onion till soft", "Add ginger-garlic + tomato, cook mushy", "Add spices + salt", "Add spinach paste, cook 3–4 mins", "Add paneer cubes, mix gently", "Add cream and cook 2 mins", "Done! Bright green palak paneer ready 😄"],
            "cleanup": "Rinse the blender and pan immediately to keep the green color from staining!"
        })

    if "vegetable biryani" in query:
        return jsonify({
            "name": "Vegetable Biryani",
            "ingredients": ["1 cup basmati rice", "1½ cups mixed veggies (carrot, beans, peas, potato)", "1 onion (sliced)", "1 tomato (chopped)", "2 tbsp oil or ghee", "1 tsp ginger-garlic paste", "½ tsp turmeric", "1 tsp chilli powder", "1 tsp biryani/garam masala", "Salt", "2 cups water", "Coriander/mint leaves"],
            "pro_tip": "Soak rice for fluffy grains. Don’t stir too much (rice breaks). Cook on low flame. Add little ghee for extra aroma. Colorful, tasty, and perfect one-pot meal! 🍚🥕 ✨",
            "process": ["Wash rice and soak 10 mins.", "Heat oil, fry onion till golden.", "Add ginger-garlic + tomato, cook soft.", "Add veggies + spices + salt.", "Add rice + water, mix gently.", "Cover and cook 10–12 mins till rice soft.", "Fluff with fork and add coriander.", "Done! Hot veg biryani ready 😄"],
            "cleanup": "Soak the pot immediately so the rice grains don't harden and stick!"
        })
    # --- New Recipe: Mushroom Ravioli ---
    if "mushroom ravioli" in query or "ravioli" in query:
        return jsonify({
            "name": "Mushroom Ravioli",
            "ingredients": [
                "10–12 ravioli sheets or wonton wrappers", 
                "1 cup mushrooms (very finely chopped)", 
                "2 tbsp onion (chopped)", 
                "1 tsp garlic (chopped)", 
                "2 tbsp butter or oil", 
                "2 tbsp grated cheese", 
                "Salt + pepper", 
                "Oregano/herbs"
            ],
            "pro_tip": "Chop mushrooms very small. Seal edges tight (no opening). Don’t overboil (gets mushy). Toss gently (they are soft). Add extra butter/cheese for more taste. Soft outside, juicy inside, super yummy pasta pockets! 🍄🥟",
            "process": [
                "Heat butter, cook garlic + onion", 
                "Add mushrooms, cook till dry", 
                "Add salt + pepper + cheese, mix", 
                "Place 1 spoon filling on sheet", 
                "Cover with another sheet, press edges to seal", 
                "Boil in water 3–4 mins till they float", 
                "Toss with butter or sauce", 
                "Done! Soft mushroom ravioli ready 😄"
            ],
            "cleanup": "Clean the pot and work surface immediately to prevent the ravioli dough from sticking and drying out!"
        })

    # --- New Recipe: Bruschetta ---
    if "bruschetta" in query:
        return jsonify({
            "name": "Bruschetta",
            "ingredients": ["1 bread loaf or baguette (slices)", "2 tomatoes (small cubes)", "2 tbsp onion (finely chopped)", "1 tsp garlic (chopped)", "1 tbsp olive oil or butter", "Salt + pepper", "Oregano/mixed herbs", "Coriander or basil leaves", "Cheese (optional)"],
            "pro_tip": "Use crispy bread (not soft). Cut tomatoes small (easy to eat). Add topping just before serving (no soggy bread). Drizzle olive oil for extra flavor. Crunchy outside, juicy inside, super tasty snack! 🍅🍞",
            "process": ["Toast bread slices till crispy", "In bowl, mix tomato + onion + garlic", "Add salt + pepper + herbs + oil", "Put 1 spoon topping on each toast", "Add cheese if you like", "Serve immediately", "Done! Fresh bruschetta ready 😄"],
            "cleanup": "Wipe the cutting board immediately to prevent tomato juice from staining!"
        })
    # --- New Recipe: Ratatouille ---
    if "ratatouille" in query:
        return jsonify({
            "name": "Ratatouille",
            "ingredients": [
                "1 zucchini (round slices)", 
                "1 eggplant/brinjal (slices)", 
                "1 tomato (slices)", 
                "1 capsicum (chunks)", 
                "1 onion (chopped)", 
                "2 tbsp oil or olive oil", 
                "2 tbsp tomato sauce/puree", 
                "1 tsp garlic (chopped)", 
                "Salt + pepper", 
                "Oregano/herbs"
            ],
            "pro_tip": "Cut veggies same size (cook evenly). Don’t overcook (keep little crunch). Use olive oil for better flavor. Serve with bread, rice, or pasta. Healthy, juicy, and super tasty veggie dish! 🍆🍅",
            "process": [
                "Heat oil, cook garlic + onion", 
                "Add tomato sauce + salt + herbs", 
                "Add all veggies", 
                "Mix gently", 
                "Cover and cook 8–10 mins till soft", 
                "Stir once and serve warm", 
                "Done! Colorful ratatouille ready 😄"
            ],
            "cleanup": "Clean the pan immediately while warm to prevent the tomato sauce and vegetable juices from sticking!"
        })   
    # --- New Recipe: Quiche Florentine ---
    if "quiche florentine" in query or "quiche" in query:
        return jsonify({
            "name": "Quiche Florentine",
            "ingredients": [
                "1 pie crust or tart base",
                "1 cup spinach (chopped)",
                "3 eggs",
                "1 cup milk or cream",
                "1 cup grated cheese",
                "1 tbsp butter or oil",
                "1 tsp garlic (chopped)",
                "Salt + pepper",
                "Oregano/herbs (optional)"
            ],
            "pro_tip": "Squeeze water from spinach (no soggy pie). Don’t overfill crust. Bake till center is set (not watery). Tastes great warm or cold. Fluffy, creamy, and super yummy snack/meal! 🥧🥬",
            "process": [
                "Heat butter, cook garlic + spinach till soft",
                "In bowl, mix eggs + milk + salt + pepper + cheese",
                "Put spinach in pie crust",
                "Pour egg mixture on top",
                "Bake at 180°C for 20–25 mins",
                "Cool 5 mins, slice and serve",
                "Done! Soft, cheesy quiche ready 😄"
            ],
            "cleanup": "Clean the egg-mixing bowl immediately to prevent the egg protein from drying and sticking to the surface!"
        })         
    # --- New Recipe: French Onion Soup ---
    if "french onion soup" in query or "onion soup" in query:
        return jsonify({
            "name": "French Onion Soup",
            "ingredients": [
                "3 big onions (thin slices)",
                "2 tbsp butter or oil",
                "3 cups water or veg stock",
                "1 tsp garlic (chopped)",
                "Salt + pepper",
                "2 bread slices",
                "½ cup grated cheese"
            ],
            "pro_tip": "Cook onions slowly (sweet taste comes out). Don’t rush browning. Use thick bread (won’t sink fast). Add extra cheese for yummy stretch. Sweet, cheesy, and super comforting soup! 🧅🍲",
            "process": [
                "Heat butter in pan",
                "Add onions, cook slowly till brown and soft",
                "Add garlic, cook 1 min",
                "Add water/stock + salt + pepper",
                "Boil 5–7 mins",
                "Pour soup into bowl",
                "Put toasted bread + cheese on top",
                "Heat till cheese melts",
                "Done! Warm French onion soup ready 😄"
            ],
            "cleanup": "Soak the soup bowls immediately to make it easier to remove the melted cheese from the rim!"
        })
    # --- New Recipe: Veggie Galette ---
    if "veggie galette" in query or "galette" in query:
        return jsonify({
            "name": "Veggie Galette",
            "ingredients": [
                "1 ready pie dough or pizza dough",
                "1 cup mixed veggies (capsicum, zucchini, onion, carrot)",
                "2 tbsp cheese (optional)",
                "1 tbsp oil or butter",
                "1 tsp garlic (chopped)",
                "Salt + pepper",
                "Oregano/herbs",
                "1 tbsp milk or butter (for brushing)"
            ],
            "pro_tip": "Don’t overfill (hard to fold). Cut veggies thin (cook fast). Bake till crust is golden brown. Serve warm for best taste. Crispy outside, juicy inside, super yummy pie! 🥧🥕",
            "process": [
                "Heat oil, cook veggies 3–4 mins",
                "Add salt + pepper + herbs",
                "Roll dough into flat circle",
                "Put veggies in center (leave edges)",
                "Sprinkle cheese",
                "Fold edges over filling",
                "Brush milk/butter on crust",
                "Bake at 180°C for 20 mins till golden",
                "Done! Crispy veggie galette ready 😄"
            ],
            "cleanup": "Wipe any flour or vegetable bits from your rolling surface immediately to prevent them from hardening!"
        })
    if "cheese souffle" in query or "souffle" in query:
        return jsonify({
            "name": "Cheese Soufflé",
            "ingredients": [
                "2 eggs", 
                "2 tbsp butter", 
                "2 tbsp maida (flour)", 
                "1 cup milk", 
                "½–1 cup grated cheese", 
                "Salt + pepper", 
                "Pinch oregano (optional)"
            ],
            "pro_tip": "Beat egg whites until stiff peaks form and fold very gently to keep the air in. Serve immediately before it deflates! 🧀🥚",
            "process": [
                "Heat butter, add flour, cook 1 min", 
                "Slowly add milk, stir → thick sauce", 
                "Add cheese + salt + pepper", 
                "Separate eggs (yolk & white)", 
                "Mix yolks into sauce", 
                "Beat egg whites till fluffy", 
                "Gently fold whites into mixture", 
                "Pour into greased bowl", 
                "Bake at 180°C for 15–18 mins till puffed", 
                "Done! Soft, fluffy cheese soufflé ready 😄"
            ],
            "cleanup": "Soak the ramekin or baking dish immediately; baked-on cheese and egg can be stubborn once cooled!"
        })
  

    return jsonify({
        "name": f"{query.title()}",
        "ingredients": ["Chef's Selection", "Fresh Spices", "Emerald Herbs"],
        "pro_tip": "A pinch of confidence is the best seasoning! ✨",
        "process": ["Gather ingredients.", "Cook slowly.", "Plate beautifully."],
        "cleanup": "A clean station is a happy station!"
    })

if __name__ == "__main__":
    app.run(debug=True)