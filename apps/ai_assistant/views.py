from django.shortcuts import render, redirect
from django.conf import settings
from django.contrib.auth.decorators import login_required
import random
import re
import urllib.request
import urllib.parse
import json

try:
    import google.generativeai as genai
    GENAI_AVAILABLE = True
except ImportError:
    GENAI_AVAILABLE = False


def get_wikipedia_summary(query):
    try:
        # Search for the best matching article
        search_url = f"https://en.wikipedia.org/w/api.php?action=query&list=search&srsearch={urllib.parse.quote(query)}&utf8=&format=json"
        req = urllib.request.Request(search_url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req) as response:
            search_data = json.loads(response.read().decode())
            
        if not search_data['query']['search']:
            return None
            
        title = search_data['query']['search'][0]['title']
        
        # Get the summary of the article
        summary_url = f"https://en.wikipedia.org/w/api.php?action=query&format=json&prop=extracts&exintro&explaintext&titles={urllib.parse.quote(title)}"
        req2 = urllib.request.Request(summary_url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req2) as response:
            summary_data = json.loads(response.read().decode())
            
        pages = summary_data['query']['pages']
        for page_id in pages:
            extract = pages[page_id].get('extract', '')
            if extract:
                # Truncate to a reasonable length for chat
                if len(extract) > 400:
                    extract = extract[:400] + "..."
                return f"🧠 *I pulled some live data for you on '{title}':*\n\n{extract}"
    except Exception as e:
        return None
    return None

@login_required(login_url='/accounts/login/')
def chat(request):
    # Initialize chat history from session or create empty list
    if 'chat_history' not in request.session:
        request.session['chat_history'] = []
    
    chat_history = request.session['chat_history']

    if request.method == 'POST':
        user_message = request.POST.get('message', '').strip()
        if not user_message:
            return redirect('ai_assistant:chat')
            
        # Append user message
        chat_history.append({'sender': 'user', 'text': user_message})
        
        api_key = settings.GEMINI_API_KEY
        
        if not api_key or api_key == 'your_api_key_here' or len(api_key) < 10:
            # Full Dynamic Web-Search & Expert Chatbot
            lower_msg = user_message.lower()
            
            # 1. Check our proprietary expert knowledge base first
            from .knowledge_base import get_expert_response
            expert_answer = get_expert_response(user_message)
            
            if expert_answer:
                bot_reply = expert_answer
            else:
                # 2. If the expert DB doesn't have it, search Wikipedia
                wiki_answer = get_wikipedia_summary(user_message + " fitness anatomy exercise")
                
                if wiki_answer:
                    bot_reply = wiki_answer
                elif re.search(r'\b(hi|hello|hey)\b', lower_msg):
                    bot_reply = "Hi there! I am your FitNova Expert Coach. I am loaded with hundreds of gym details and exercises. Ask me anything about muscles, diets, or routines!"
                else:
                    responses = [
                        "That's interesting! How does that align with your fitness goals?",
                        "Keep up the great work. Every step counts towards a healthier you!",
                        "Remember to stay hydrated and get plenty of rest.",
                        "I'm here to support your fitness journey. Want to log a new workout?",
                        "Could you rephrase that? I'm searching my fitness database!"
                    ]
                    bot_reply = random.choice(responses)
                
            chat_history.append({'sender': 'bot', 'text': bot_reply})
        elif not GENAI_AVAILABLE:
            bot_reply = "Google Gemini library is not installed. Using local knowledge base only."
            chat_history.append({'sender': 'bot', 'text': bot_reply})
        else:
            try:
                # Configure Gemini
                genai.configure(api_key=api_key)
                model = genai.GenerativeModel(
                    'gemini-1.5-flash',
                    system_instruction="You are FitNova AI, a highly motivating and knowledgeable fitness and nutrition coach. Give concise, practical advice."
                )
                history = []
                for msg in chat_history[:-1]:
                    if any(kw in msg['text'] for kw in ["API Key Missing", "simulated response", "encountered an error"]):
                        continue
                    role = "user" if msg['sender'] == 'user' else "model"
                    history.append({"role": role, "parts": [msg['text']]})
                chat_session = model.start_chat(history=history)
                response = chat_session.send_message(user_message)
                chat_history.append({'sender': 'bot', 'text': response.text})
            except Exception as e:
                bot_reply = f"Sorry, I encountered an error connecting to Google Gemini: {str(e)}"
                chat_history.append({'sender': 'bot', 'text': bot_reply})
        
        # Save session
        request.session.modified = True
        return redirect('ai_assistant:chat')
        
    suggested_questions = [
        "How do I build bigger biceps?",
        "What should I eat to lose fat?",
        "Is creatine safe to take?",
        "Best workout split for beginners?",
        "How much protein do I need per day?",
        "How do I get a six pack?",
        "What is progressive overload?",
        "How to improve my running?",
    ]
    return render(request, 'ai_assistant/chat.html', {
        'chat_history': chat_history,
        'suggested_questions': suggested_questions,
    })

@login_required(login_url='/accounts/login/')
def clear_chat(request):
    if 'chat_history' in request.session:
        del request.session['chat_history']
    return redirect('ai_assistant:chat')
