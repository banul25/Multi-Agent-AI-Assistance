
import sys
import os
# Allow importing from intent folder
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from intent.predict import predict_intent
from intent.labels import LABEL_TO_AGENT
print(LABEL_TO_AGENT)

from . import billing
from . import technical
from . import product
from . import complaint
from . import faq

def route(query):

    query_lower = query.lower()

    # ----------------------------------
    # TechMart Keyword Routing
    # ----------------------------------

    if any(word in query_lower for word in [
        "install", "installation", "setup",
        "password", "login", "software",
        "manual", "license"
    ]):
        print("\nKeyword Routing -> Technical Agent")
        return technical.handle(query)

    if any(word in query_lower for word in [
        "refund", "payment", "price", "return",
        "money back","cancel order","payment",
        "pricing", "shipping", "delivery",
        "invoice", "bill"
    ]):
        print("\nKeyword Routing -> Billing Agent")
        return billing.handle(query)

    # Complaint first
    if any(word in query_lower for word in [
        "complaint",
        "damaged",
        "broken",
        "defective",
        "issue",
        "faulty"
    ]):
        print("\nKeyword Routing -> Complaint Agent")
        return complaint.handle(query)

    # Product second
    if any(word in query_lower for word in [
        "product",
        "feature",
        "specification",
        "warranty",
        "model",
        "availability"  "laptop",
        "earbuds",
        "monitor",
        "keyboard",
       "mouse",
     "product"
      ]):
        print("\nKeyword Routing -> Product Agent")
        return product.handle(query)

    # ----------------------------------
    # Banking77 Intent Classifier
    # ----------------------------------

    label = predict_intent(query)

    print(f"\nPredicted Label: {label}")

    agent = LABEL_TO_AGENT.get(label, "faq")

    print("Mapped Agent:", agent)

    if agent == "billing":
        return billing.handle(query)

    elif agent == "technical":
        return technical.handle(query)
    
    elif agent == "complaint":
        return complaint.handle(query)

    elif agent == "product":
        return product.handle(query)



    else:
        return faq.handle(query)
    
if __name__ == "__main__":

    print("=" * 50)
    print("Multi-Agent Router")
    print("=" * 50)

    while True:

        query = input("\nAsk a question (exit to quit): ")

        if query.lower() == "exit":
            break

        result = route(query)

        print("\nSelected Agent:", result["agent"])
        print("Response:\n")
        print(result["response"])