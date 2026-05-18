import re

FITNESS_KNOWLEDGE = [
    # ──── MUSCLE GROUPS ────
    {
        "keywords": ["bicep", "biceps", "arm curl", "curls"],
        "response": "💪 **Biceps Training:**\nTo build bigger biceps, focus on these top exercises:\n\n• **Barbell Curl** — 3×8-12 (heavy compound builder)\n• **Dumbbell Hammer Curl** — 3×10-15 (hits brachialis for thickness)\n• **Incline Dumbbell Curl** — 3×10-12 (deep stretch at bottom)\n• **Cable Curl** — 3×12-15 (constant tension)\n\n🔑 *Pro Tips:* Keep elbows pinned to your sides. Don't swing your torso. Full range of motion beats heavy ego-lifting every time."
    },
    {
        "keywords": ["tricep", "triceps"],
        "response": "💪 **Triceps Training:**\nYour triceps make up **⅔ of your upper arm** — don't neglect them!\n\n• **Close-Grip Bench Press** — 3×6-10 (heavy compound)\n• **Cable Tricep Pushdown** — 3×12-15 (constant tension)\n• **Overhead Dumbbell Extension** — 3×10-12 (stretches the long head)\n• **Skull Crushers (EZ-bar)** — 3×10-12\n\n🔑 *Pro Tip:* Focus on squeezing the tricep at full extension."
    },
    {
        "keywords": ["chest", "pecs", "pec", "bench press", "push up"],
        "response": "🏋️ **Chest Training:**\nA complete chest routine needs both pressing and flying movements:\n\n• **Barbell Bench Press** — 4×5-8 (overall mass)\n• **Incline Dumbbell Press** — 3×8-12 (upper chest)\n• **Decline Press** — 3×8-12 (lower chest)\n• **Cable Crossovers / Pec Deck** — 3×15 (inner chest stretch)\n• **Dips** — 3×10-15 (great bodyweight chest finisher)\n\n🔑 *Pro Tip:* Retract your shoulder blades before pressing to protect your rotator cuffs."
    },
    {
        "keywords": ["back", "lats", "lat", "wings", "row", "pull up", "pullup", "deadlift"],
        "response": "🦅 **Back Training:**\nBuild a wide, thick back with vertical AND horizontal pulls:\n\n• **Pull-Ups / Lat Pulldown** — 4×8-12 (width & lats)\n• **Barbell Row** — 3×6-10 (overall thickness)\n• **Seated Cable Row** — 3×10-12 (mid-back)\n• **Face Pulls** — 3×15-20 (rear delts & posture — critical!)\n• **Deadlift** — 3×5 (king of all back thickness builders)\n\n🔑 *Pro Tip:* Initiate every pull by depressing your scapula first, not by bending your arms."
    },
    {
        "keywords": ["shoulder", "shoulders", "delt", "delts", "overhead press"],
        "response": "🏋️ **Shoulder Training:**\nHit all 3 deltoid heads for complete, round shoulders:\n\n• **Overhead Press (Barbell/Dumbbell)** — 4×6-10 (front & overall)\n• **Lateral Raises** — 3×15-20 (side delts — KEY for width)\n• **Rear Delt Fly / Face Pulls** — 3×15 (rear delts for balance)\n• **Arnold Press** — 3×10-12 (great for full delt activation)\n\n🔑 *Pro Tip:* Lateral raises are often more important than pressing for aesthetic shoulder width. Don't skip them!"
    },
    {
        "keywords": ["leg", "legs", "quads", "quadricep", "hamstring", "calves", "calf", "squat", "lunge"],
        "response": "🦵 **Leg Training:**\nNever skip leg day! A balanced leg routine:\n\n• **Barbell Squat** — 4×6-10 (king of leg exercises)\n• **Romanian Deadlift (RDL)** — 3×8-12 (hamstrings & glutes)\n• **Leg Press** — 3×10-15 (quad volume without axial load)\n• **Leg Extensions + Leg Curls** — 3×12-15 each (isolation)\n• **Standing Calf Raises** — 4×15-20 (calves need high reps!)\n\n🔑 *Pro Tip:* Go deep on squats (below parallel) for maximum glute and quad activation."
    },
    {
        "keywords": ["glute", "glutes", "butt", "hip", "hips"],
        "response": "🍑 **Glute Training:**\nThe glutes are the biggest muscle group — train them hard!\n\n• **Hip Thrust (Barbell)** — 4×10-15 (best glute isolation exercise)\n• **Romanian Deadlift** — 3×10-12 (stretch + load)\n• **Bulgarian Split Squat** — 3×10 each leg (unilateral power)\n• **Cable Kickback** — 3×15 (isolation finish)\n• **Sumo Deadlift** — 3×6-8 (wide stance hits glutes more)\n\n🔑 *Pro Tip:* Squeeze the glute hard at the top of every rep for maximum activation."
    },
    {
        "keywords": ["abs", "core", "six pack", "sixpack", "belly", "stomach", "midsection"],
        "response": "🔥 **Core & Abs Training:**\nAbs are **built in the gym, revealed in the kitchen!**\n\n• **Cable Crunch** — 3×12-15 (add resistance!)\n• **Hanging Leg Raise** — 3×10-15 (lower abs)\n• **Plank** — 3×45-60 seconds (anti-extension stability)\n• **Ab Wheel Rollout** — 3×10 (advanced, great for core strength)\n• **Oblique Twist** — 3×12 each side\n\n🔑 *The real secret to a six pack:* Lower your body fat with a caloric deficit. You can't out-crunch a bad diet."
    },

    # ──── NUTRITION ────
    {
        "keywords": ["diet", "eat", "eating", "food", "meal", "nutrition", "hungry", "what to eat"],
        "response": "🥗 **Nutrition Fundamentals:**\nYour diet determines **80% of your results**.\n\n**To Lose Weight:** Be in a Caloric Deficit (eat less than you burn)\n**To Gain Muscle:** Be in a slight Caloric Surplus (200-300 cal above maintenance)\n\n**Macro breakdown:**\n• 🥩 Protein: 0.8–1g per pound of body weight\n• 🍚 Carbs: Primary energy source — eat more on training days\n• 🥑 Fat: Essential for hormones — don't go below 0.3g/lb\n\n**Best foods:** Chicken breast, lean beef, eggs, rice, sweet potatoes, oats, vegetables, Greek yogurt."
    },
    {
        "keywords": ["protein"],
        "response": "🥩 **All About Protein:**\nProtein is the **building block of muscle.** Without enough, you won't grow.\n\n**Target:** 0.8–1g per pound of bodyweight per day\n\n**Best sources:**\n• Chicken breast & turkey (lean, high protein)\n• Eggs & egg whites\n• Lean beef & salmon\n• Greek yogurt & cottage cheese\n• Whey/casein protein powder\n• Lentils & tofu (plant-based options)\n\n🔑 *Pro Tip:* Spread protein evenly across 4-5 meals for optimal muscle protein synthesis."
    },
    {
        "keywords": ["calories", "calorie", "how many calories", "caloric", "tdee", "maintenance"],
        "response": "🔢 **Understanding Calories:**\n\n**TDEE (Total Daily Energy Expenditure)** = your maintenance calories.\n\n**To estimate your TDEE:**\n• Sedentary: BMR × 1.2\n• Light exercise: BMR × 1.375\n• Moderate exercise: BMR × 1.55\n• Heavy exercise: BMR × 1.725\n\n**For your goal:**\n• 🔽 Fat Loss: Eat 300–500 kcal BELOW TDEE\n• 🔼 Muscle Gain: Eat 200–300 kcal ABOVE TDEE\n• ➡️ Maintenance: Eat AT your TDEE\n\n🔑 *Pro Tip:* Track for 2 weeks to find your true maintenance, then adjust accordingly."
    },

    # ──── FAT LOSS & CARDIO ────
    {
        "keywords": ["fat loss", "lose weight", "lose fat", "cut", "cutting", "cardio", "weight loss", "slim", "shred", "lean"],
        "response": "🏃 **Fat Loss Strategy:**\nThe #1 rule: **You MUST be in a caloric deficit.** Everything else is secondary.\n\n**Sustainable approach:**\n1. Create a 300–500 kcal/day deficit\n2. Keep protein HIGH (0.8–1g/lb) to preserve muscle\n3. Keep lifting weights — don't switch to pure cardio!\n4. Add cardio as a bonus:\n   • **LISS** (walking, cycling 45min) — easy, sustainable, great for recovery\n   • **HIIT** (sprints, 20min) — time-efficient, burns more in less time\n\n🔑 *The truth:* Cardio is optional. Diet is mandatory. 1 hour of cardio = about 300-500 kcal — one meal."
    },

    # ──── MUSCLE GAIN ────
    {
        "keywords": ["muscle", "bulk", "bulking", "gain weight", "gain muscle", "mass", "hypertrophy", "bigger"],
        "response": "📈 **Muscle Gain (Bulking) Guide:**\nTo build muscle you need 3 non-negotiables:\n\n1. **Caloric Surplus** — Eat 200–300 kcal above your maintenance\n2. **Progressive Overload** — Gradually lift heavier or do more reps/sets over time\n3. **Recovery** — Sleep 7–9 hours. Muscles grow at rest, not during training!\n\n**Optimal setup:**\n• Train 4–6 days/week\n• 3–5 sets per exercise, 6–15 rep range\n• Prioritize compound lifts (squat, deadlift, bench, row)\n• Eat protein every 3-4 hours"
    },

    # ──── SUPPLEMENTS ────
    {
        "keywords": ["creatine", "supplement", "supplements", "pre-workout", "preworkout", "protein powder", "whey", "bcaa", "bcaas"],
        "response": "💊 **Supplements — What Actually Works:**\n\n**Tier 1 (Strong evidence):**\n• **Creatine Monohydrate** (5g/day) — #1 most researched. Improves strength, power, and muscle fullness.\n• **Whey/Casein Protein** — Convenient way to hit daily protein goals.\n• **Caffeine** — Proven performance enhancer. Found in most pre-workouts.\n\n**Tier 2 (Good evidence):**\n• **Beta-Alanine** — Reduces muscle burn during high-rep sets.\n• **Citrulline Malate** — Improves blood flow and pumps.\n\n**Skip:**\n• BCAAs (redundant if protein intake is adequate)\n• Most 'fat burner' pills\n\n🔑 *Truth:* 90% of your results come from training + diet. Supplements are maybe 5-10% extra."
    },

    # ──── WORKOUT PLANS ────
    {
        "keywords": ["routine", "split", "program", "plan", "schedule", "workout plan", "training plan"],
        "response": "📅 **Best Workout Splits:**\n\n**Beginner (3 days/week):**\n✅ **Full Body** — Squats, bench, rows, OHP, deadlifts. Simple and highly effective for newbies.\n\n**Intermediate (4 days/week):**\n✅ **Upper / Lower** — Day 1: Upper, Day 2: Lower, Day 3: Rest, Day 4: Upper, Day 5: Lower\n\n**Advanced (5-6 days/week):**\n✅ **Push / Pull / Legs (PPL)** — Push (chest/shoulders/triceps), Pull (back/biceps), Legs. Most popular advanced split.\n✅ **Arnold Split** — Chest+Back, Shoulders+Arms, Legs\n\n🔑 *The best split is the one you'll stick to consistently!*"
    },
    {
        "keywords": ["progressive overload", "overload", "get stronger", "strength"],
        "response": "📈 **Progressive Overload — The #1 Key to Growth:**\nProgressve overload means consistently making your workouts harder over time. Without it, your body has no reason to grow.\n\n**Ways to progressively overload:**\n• Add weight (most obvious)\n• Add reps with the same weight\n• Add sets\n• Decrease rest time\n• Improve form / range of motion\n• Increase training frequency\n\n🔑 *Pro Tip:* Keep a workout log! You can't track progress you don't record. Even adding 1 rep or 1kg per week compounds massively over months."
    },
    {
        "keywords": ["sleep", "recovery", "rest", "rest day", "overtraining"],
        "response": "😴 **Recovery & Sleep — The Missing Link:**\nMost people under-appreciate recovery. Your muscles **grow while you sleep**, not while you train.\n\n**For optimal recovery:**\n• Sleep 7–9 hours every night\n• Take 1-2 rest days per week\n• Eat enough protein (rebuilds muscle tissue)\n• Stay hydrated (0.5–1 oz per lb of bodyweight)\n• Manage stress (high cortisol kills muscle growth)\n\n🔑 *Signs of overtraining:* Persistent fatigue, strength decreasing, mood dropping, poor sleep. If this sounds like you — take a deload week!"
    },
    {
        "keywords": ["water", "hydration", "hydrate", "drink water"],
        "response": "💧 **Hydration for Performance:**\nDehydration of just 2% of body weight can reduce performance by up to 20%!\n\n**Daily target:** ~0.5–1 oz of water per pound of bodyweight\n(For a 70kg/154lb person: ~2.3–4.5 liters)\n\n**Around workouts:**\n• Before: 500ml 2 hours prior\n• During: 200-250ml every 20 minutes\n• After: Rehydrate based on sweat loss\n\n🔑 *Pro Tip:* Your urine should be pale yellow. Dark yellow = dehydrated. Clear = drinking too much."
    },
    {
        "keywords": ["beginner", "start", "starting", "new to gym", "first time", "where to start", "how to start"],
        "response": "🌟 **Beginner's Guide to the Gym:**\nWelcome! Here's your roadmap for the first 3 months:\n\n**Week 1-4: Build the foundation**\n• Learn the 5 big lifts: Squat, Deadlift, Bench Press, Overhead Press, Row\n• Go 3 days/week (Full Body program — e.g., StrongLifts 5×5)\n• Focus on FORM, not weight\n\n**Week 5-12: Build the habit**\n• Add weight gradually (progressive overload)\n• Track every workout\n• Nail your diet: 0.8g protein/lb bodyweight\n\n🔑 *Most important:* **Show up consistently.** A 70% effort 4 days a week beats 100% effort once a week."
    },
    {
        "keywords": ["running", "run", "marathon", "5k", "10k", "cardio plan"],
        "response": "🏃 **Running & Endurance Training:**\n\n**For beginners (Couch to 5K plan):**\n• Week 1-2: Walk 5 min, run 1 min, repeat 6x\n• Week 3-4: Walk 3 min, run 2 min, repeat 5x\n• Week 5-6: Walk 2 min, run 5 min, repeat 4x\n• Week 7-8: Run 20 min continuously\n\n**For general fitness:**\n• 3 runs/week (2 easy, 1 longer run)\n• Easy runs: You should be able to hold a conversation\n• Build mileage by no more than 10% per week\n\n🔑 *Pro Tip:* Invest in proper running shoes. Shin splints and knee pain are often caused by poor footwear."
    },
    {
        "keywords": ["yoga", "flexibility", "stretch", "stretching", "mobility"],
        "response": "🧘 **Yoga, Flexibility & Mobility:**\nMobility is the most neglected aspect of fitness — and it makes everything else better.\n\n**Benefits:**\n• Reduces injury risk\n• Improves lifting mechanics (deeper squats, better posture)\n• Reduces muscle soreness and stiffness\n• Improves athletic performance\n\n**Recommended routine:**\n• Dynamic warm-up BEFORE lifting (leg swings, arm circles, hip rotations)\n• Static stretching AFTER lifting (hold 30-60 seconds)\n• Yoga 1-2x per week for full-body mobility\n\n🔑 *Target zones:* Hip flexors, hamstrings, thoracic spine, and shoulders are most critical for gym-goers."
    },
    {
        "keywords": ["weight", "bmi", "body fat", "body composition", "body weight"],
        "response": "⚖️ **Body Composition vs. Weight:**\nThe scale lies! Body **composition** matters more than raw bodyweight.\n\n**Key metrics:**\n• **BMI** — Rough estimate only, doesn't account for muscle\n• **Body Fat %** — Far more useful\n  • Men: Athletic 6-13%, Fitness 14-17%, Average 18-24%\n  • Women: Athletic 14-20%, Fitness 21-24%, Average 25-31%\n\n**To track body composition:**\n• Weekly progress photos (most practical)\n• Measuring tape (waist, hips, arms)\n• DEXA scan (most accurate, done at clinics)\n\n🔑 *Remember:* You can be the same weight but look completely different as you swap fat for muscle (body recomposition)."
    },
    {
        "keywords": ["hi", "hello", "hey", "sup", "what's up", "good morning", "help"],
        "response": "👋 **Hey there!** I'm your **FitNova AI Coach** — your personal expert on everything fitness and nutrition.\n\nHere's what I can help you with:\n\n💪 **Muscle building** — exercise guides for every muscle group\n🥗 **Nutrition** — macros, calories, meal planning\n🔥 **Fat loss** — science-backed strategies that actually work\n💊 **Supplements** — what's worth it and what isn't\n📅 **Workout plans** — splits for beginners to advanced athletes\n\nJust ask me anything!"
    },
]

def get_expert_response(user_message):
    lower_msg = user_message.lower()
    for item in FITNESS_KNOWLEDGE:
        for keyword in item['keywords']:
            if re.search(r'\b' + re.escape(keyword) + r'\b', lower_msg):
                return item['response']
    return None
