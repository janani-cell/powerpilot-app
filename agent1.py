import streamlit as st
import google.generativeai as genai
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

genai.configure(api_key=" ") 
model = genai.GenerativeModel("gemini-3.5-flash-lite")

st.title("PowerPilot - Agent 1")

knowledge = [
    "If units cross 200, per unit rate becomes higher slab, bill increases fast",
    "AC uses 1500 watts, 1 AC for 8 hours uses 12 units per day",
    "Fridge runs 24 hours, old fridge uses more power than new 5-star fridge",
    "Heater and geyser use very high power in winter, bill jumps",
    "Using more units than last month is main reason bill increases"
]
vectorizer = TfidfVectorizer()
vectors = vectorizer.fit_transform(knowledge)

def calculator_tool(current, last, bill, last_bill):
    diff_units = current - last
    diff_bill = bill - last_bill
    percent = (diff_units / last * 100) if last > 0 else 0
    return diff_units, diff_bill, percent

def search_tool(question):
    q_vec = vectorizer.transform([question])
    scores = cosine_similarity(q_vec, vectors)[0]
    best = scores.argmax()
    return knowledge[best], scores[best] * 100

last_units = st.number_input("Last Month Units", value=190)
current_units = st.number_input("This Month Units", value=250)
bill = st.number_input("This Month Bill Rs.", value=2100)
last_bill = st.number_input("Last Month Bill Rs.", value=1500)
problem = st.text_input("Problem? e.g. AC used more")

if st.button("Analyze - Full AI"):
    diff_units, diff_bill, percent = calculator_tool(current_units, last_units, bill, last_bill)
    st.write(f"{diff_units} units more, {percent:.1f}% more, Rs {diff_bill} extra")

    
    if diff_units <= 0:
        st.write("### Bill is NOT High! Your usage is same or less than last month. No need to worry!")
        st.stop()

    best_knowledge, match = search_tool(problem if problem else "bill high")
    st.write(f"{match:.1f}% match - {best_knowledge}")

    if current_units > 200:
        st.write("- Crossed 200 slab, rate higher")

    try:
        prompt = f"""You are PowerPilot Agent 1.
        Facts: Used {diff_units} units more, {percent:.1f}% more, Bill increased Rs {diff_bill}.
        Knowledge: {best_knowledge}
        Problem: {problem}
        Explain in 3 simple points why bill is high."""
        response = model.generate_content(prompt)
        st.write(response.text)
    except Exception as e:
        st.write(f"REAL GEMINI ERROR: {e}")

      PowerPilot Agent 1 - Agentic AI + Generative AI + Logic + Vector Database that explains why your electricity bill is high
