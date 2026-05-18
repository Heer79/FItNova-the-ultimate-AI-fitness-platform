
# 🌌 FitNova | The Ultimate AI-Powered Fitness & Nutrition Platform

[![Django](https://img.shields.io/badge/Framework-Django%204.x%2F5.x-092E20?style=for-the-badge&logo=django&logoColor=white)](https://www.djangoproject.com/)
[![Python](https://img.shields.io/badge/Language-Python%203.x-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Google Gemini](https://img.shields.io/badge/AI_Engine-Google%20Gemini%201.5-6366F1?style=for-the-badge&logo=google-gemini&logoColor=white)](https://deepmind.google/technologies/gemini/)
[![CSS3](https://img.shields.io/badge/UI_Style-Premium_Glassmorphism-10B981?style=for-the-badge&logo=css3&logoColor=white)](#design-aesthetics)
[![License: MIT](https://img.shields.io/badge/License-MIT-F59E0B?style=for-the-badge)](https://opensource.org/licenses/MIT)

FitNova is a premium, next-generation personal fitness ecosystem that consolidates workout logging, macro tracking, milestone-setting, and real-time custom coaching into a **stunning, glassmorphic visual experience**. 

Powered by **Google Gemini AI**, FitNova goes beyond generic spreadsheets by acting as a 24/7 personal trainer, analyzing your activity and feeding back context-aware, highly customized health and workout suggestions.

---

## 🌟 Visual Preview & Design Aesthetics

FitNova is designed to feel alive, encouraging daily habits through delightful interactive elements and state-of-the-art aesthetics:
- **Curated Dark Palette**: Immersive deep-slate primary (`#0a0f1e` & `#111827`) paired with vibrant accents like emerald mint (`#10b981`) and electric indigo (`#6366f1`).
- **Glassmorphic Cards**: Beautiful frosted interfaces powered by custom CSS `backdrop-filter: blur(16px)` and translucent borders for a sleek, modern UI.
- **Dynamic Micro-Animations**: Smooth scale transforms, hover-triggered icon rotations, shimmer bars, and grid slide-ins to offer a highly responsive user experience.
- **Premium Typography**: Styled using professional sans-serif combinations: **Outfit** for clean bold headers and **Inter** for readable body layouts.

---

## 🚀 Core Features

### 1. 🖥️ State-of-the-Art Dashboard
A gorgeous high-fidelity command center pulling together your entire fitness profile at a single glance:
* **7-Day Caloric Chart**: Interactive daily calorie comparison (consumed vs. burned) visualized using **Chart.js**.
* **Blended Timeline**: Chronological, unified history stream matching recently logged workouts and meals.
* **Instant Lifetime Analytics**: Total calories burned, total training duration (minutes), workout counts, and active daily intake tracker.

### 2. 🏃 Smart Workout Logging & MET calculations
Track multiple exercise disciplines with absolute accuracy. Our logging engine uses the scientifically supported **MET (Metabolic Equivalent of Task)** algorithm:
* **Under the Hood Equation**:
  $$\text{Calories Burned} = \text{MET} \times \text{User Weight (70kg)} \times \left(\frac{\text{Duration in Minutes}}{60}\right)$$
* **Pre-mapped MET values**:
  * 🏃 **Running**: `9.8`
  * 🏋️ **Weightlifting**: `6.0`
  * 🚴 **Cycling**: `7.5`
  * 🏊 **Swimming**: `5.8`
  * 🧘 **Yoga**: `2.5`
  * ⚡ **Other / Custom**: `5.0`

### 3. 🥗 Macro-Balanced Nutrition Tracker
Keep your nutritional intake aligned with your calorie burn:
* Logs meal details alongside exact caloric densities.
* Detailed tracker for essential macros: **Protein (g)**, **Carbohydrates (g)**, and **Fats (g)**.
* Integrated to auto-refresh dashboard statistics as soon as you save a meal.

### 4. 🎯 Visual Milestones & Goals Tracker
A dedicated space to declare, edit, and smash milestones:
* Set goals like weight loss, lean mass gain, running milestones, or workout milestones.
* Enter a target value and unit metrics (`kgs`, `lbs`, `km`, `kcal`, `reps`).
* Interactive gradient progress bars automatically calculating exact percentages towards achievement.
* "Goal Completed" celebratory states once targets are met.

### 5. 🤖 Context-Aware AI Coach (Google Gemini Integration)
Speak directly with **FitNova Coach**, a personalized training and nutrition agent:
* **Gemini Engine**: Integrates `gemini-1.5-flash` with strict developer systems instructions, rendering response outputs that are concise, motivating, and actionable.
* **Intelligent Dual-Fallback Architecture**:
  1. *Proprietary Knowledge Database*: If the Google API key is absent, the system searches a local expert catalog containing hundreds of training tips.
  2. *Live Wiki Search Integration*: When local databases don't match, the engine utilizes the Wikipedia Web API, scraping and presenting live health summaries directly to the chat window.

---

## 🛠️ Technical Stack & Architecture

```mermaid
graph TD
    A[User Browser / Frontend CSS3 + HTML5] -->|Requests / Submits| B[Django Routing System]
    B --> C[Views & Controllers]
    C -->|Stores/Queries| D[(SQLite3 Database)]
    C -->|Dynamic Metrics| E[MET Calculation Engine]
    C -->|Chat Messages| F[AI Gateway Interface]
    F -->|Gemini Key Valid| G[Google Gemini API]
    F -->|Gemini Key Empty| H[Local Expert DB Fallback]
    H -->|No Matches Found| I[Wikipedia Web API Scraper]
```

### Backend Architecture
- **Framework**: Django 4.x / 5.x (Model-View-Template pattern)
- **Database**: SQLite3 (Clean, zero-dependency storage system)
- **Services**: Custom modular Django apps segregated into `accounts`, `dashboard`, `workouts`, `nutrition`, `goals`, and `ai_assistant`.

### Frontend Architecture
- **Rendering**: Vanilla HTML5 templates extended from a structured `base.html` context.
- **Styling**: Vanilla CSS3 custom properties (design tokens) ensuring 100% flexibility, pixel-perfect alignment, and high-quality responsiveness.
- **Visual Enhancements**: Chart.js for data visualization, Font-Awesome v6 for premium iconography.

---

## 📥 Local Installation & Setup

Set up and launch FitNova locally on your machine in just a few steps:

### 1. Clone the Repository
```bash
git clone https://github.com/YOUR_GITHUB_USERNAME/fitnova.git
cd fitnova
```

### 2. Set Up a Virtual Environment
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```
*(Make sure `google-generativeai` and `django` are successfully installed.)*

### 4. Configure Environment Variables
Create a file named `.env` in the root folder of the project:
```env
SECRET_KEY=your_django_secret_key_here
DEBUG=True
GEMINI_API_KEY=your_actual_google_gemini_api_key_here
```
*(Note: If you leave `GEMINI_API_KEY` blank or unset, FitNova will automatically transition to the offline expert database fallback system).*

### 5. Run Database Migrations
```bash
python manage.py migrate
```

### 6. Create a Superuser Account (Admin Panel access)
```bash
python manage.py createsuperuser
```

### 7. Run the Local Development Server
```bash
python manage.py runserver
```

Now, navigate to `http://127.0.0.1:8000` in your web browser, create your free account, and start your journey!

---

## 📂 Project Structure

```text
FITNESS WEB APLICATION/
│
├── apps/                        # Core Application Modules
│   ├── accounts/                # User login, registration, and sessions
│   ├── ai_assistant/            # Google Gemini and local fallback expert chatbot
│   ├── dashboard/               # Glassmorphic control center and statistics aggregator
│   ├── goals/                   # Progress-tracking and milestone setting
│   ├── nutrition/               # Calories, Protein, Carbs, and Fats trackers
│   └── workouts/                # Science-backed MET workout logger
│
├── fitness_app/                 # Main Django Project Settings
│   ├── settings/                # Separated development/production config files
│   ├── urls.py                  # Global routing configurations
│   └── wsgi.py / asgi.py
│
├── static/                      # Static Assets
│   └── css/
│       └── style.css            # Central premium styling design system
│
├── templates/                   # HTML Template Layouts
│   ├── base.html                # Global dashboard skeleton
│   ├── landing.html             # High-conversion modern landing page
│   └── [app_names]/             # Module-specific pages
│
├── manage.py                    # Django CLI administration entry point
├── db.sqlite3                   # Local SQLite Database
└── README.md                    # Repository documentation
```

---

## 📄 License
This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

<p align="center">
  Developed with ❤️ by Heer Limbachiya. Elevate your potential with <b>FitNova</b>.
</p>
=======
# FItNova-the-ultimate-AI-fitness-platform
Premium AI-powered fitness web app with Django, nutrition tracking, workouts, and smart coaching.