import sys
import os

sys.path.append(
    os.path.abspath(
        os.path.join(os.path.dirname(__file__), "..")
    )
)

from rag.generator import generate_answer

def handle(query):
    return {
        "agent": "Complaint Agent",
         "response": generate_answer(query)
    }