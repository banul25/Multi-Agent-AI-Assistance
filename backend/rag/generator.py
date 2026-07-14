import os
from dotenv import load_dotenv
from google import genai
from rag.search import search

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

def generate_answer(question):
    context = search(question)
    prompt = f"""You are a customer support assistant for TechMart Electronics. Use ONLY the information in the context below. If the context contains information related to the question, answer naturally. If the answer is not in the context, reply exactly: I couldn't find that information in the company knowledge base.

Context: {context}
Question: {question}
Answer:"""
    response = client.models.generate_content(
        model="gemini-3.5-flash",
        contents=prompt,
    )
    return response.text

if __name__ == "__main__":
    while True:
        question = input("\nAsk: ")
        if question.lower() == "exit":
            break
        print()
        print(generate_answer(question))