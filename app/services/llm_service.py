import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()


class LLMService:
    def __init__(self):
        self.client = OpenAI(
            api_key=os.getenv("GROQ_API_KEY"),
            base_url="https://api.groq.com/openai/v1"
        )

    def generate_answer(self, question: str, context: list[dict]) -> str:
        context_text = ""

        for index, source in enumerate(context, start=1):
            context_text += f"""
Source {index}
Customer question: {source["question"]}
Support answer: {source["answer"]}
Intent: {source["intent"]}
Category: {source["category"]}
"""
            
        prompt = f"""
You are a helpful customer support assistant.
Use ONLY the support knowledge below to answer the user.
Do not invent company policies, phone numbers, URLs, refund rules, or order details.

Your answer must follow these rules:
1. Be clear and friendly.
2. Keep it under 120 words.
3. Use 3 short bullet points if steps are needed.
4. Do not copy the support knowledge word-for-word.
5. Remove placeholders such as {{Customer Support Hours}}, {{Customer Support Phone Number}}, {{Website URL}}, {{Order Number}}, or {{Online Company Portal Info}}.
6. If the support knowledge is not enough, say: "I don't have enough information to answer that."

Support knowledge:
{context_text}

User question:
{question}

Final answer:
"""

        response = self.client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0.2
        )

        return response.choices[0].message.content
    