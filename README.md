# PowerPilot - Agent 1 ⚡🤖

I built my first AI Agent in 1st Year B.Tech!

PowerPilot explains WHY your electricity bill is high - in simple words.

## What is Agent 1?
Agent 1 = Agentic AI + Generative AI + Logic + Vector Database

- **Agentic AI:** Uses Tools - Calculator Tool + Vector Search Tool
- **Generative AI:** Gemini generates final answer in 3 simple points
- **Logic:** Guardrail + Slab Check - Stops AI from lying
- **Vector Database:** TF-IDF + Cosine Similarity - Finds MEANING, not just exact words

## How it Works?
1. User enters Last Month Units, This Month Units, Bill
2. Calculator Tool finds difference - How many units more? How much % more?
3. Guardrail Checks - If usage did NOT increase, it says "Bill is NOT High!" and STOPS
4. Vector Search Tool finds best knowledge - Like "AC uses 1500 watts"
5. Gemini generates final explanation in simple English

## Bug I Fixed 🐛
I tested with 0 units. AI was saying "Bill is HIGH!" even when bill was 0.
I fixed it with Guardrail - `if diff_units <= 0: st.stop()`
Lesson: AI without Logic will confidently lie!

## Tech Used
Python, Streamlit, Gemini, scikit-learn, TF-IDF

## How to Run?
1. Clone this repo
2. Put YOUR Gemini API Key in `app.py` where it says `YOUR_API_KEY_HERE`
3. Run: `streamlit run app.py`

## Next
Agent 2 - DSA Two Pointers
Agent 3 - Oracle Database
Agent 4 - BOSS Agent - Mix All

Built by a 1st Year Student - Learning Agentic AI Weekly, 1 Agent Per Week!
