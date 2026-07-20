from config import client
from rag import retrieve_context

def generate_quiz(sport, difficulty):

    context = retrieve_context(sport)

    prompt = f"""
You are an expert AI Sports Quiz Generator.

Your task is to generate EXACTLY 5 multiple-choice questions.

Sport: {sport}
Difficulty: {difficulty}

Use ONLY the information provided in the context below.

========================
CONTEXT
========================

{context}

========================
OUTPUT FORMAT
========================

# 🏆 Sports Quiz

## Sport
{sport}

## Difficulty
{difficulty}

### Question 1

Question text here?

A. Option A

B. Option B

C. Option C

D. Option D

**Correct Answer:** A

**Explanation:** Short explanation.

---

### Question 2

...

---

### Question 3

...

---

### Question 4

...

---

### Question 5

...

========================
STRICT RULES
========================

1. Generate EXACTLY 5 questions.
2. Use ONLY the given context.
3. Do NOT invent facts.
4. Each question must have EXACTLY four options:
   A.
   B.
   C.
   D.
5. Put EVERY option on a NEW LINE.
6. Leave ONE blank line between options.
7. There must be ONLY ONE correct answer.
8. Keep explanations under two sentences.
9. Format the output in valid Markdown.
10. Never place multiple options on the same line.
11. Separate every question using:
---
12. Do not output anything except the quiz.
"""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response.choices[0].message.content