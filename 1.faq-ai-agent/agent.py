import os
import sys
import logging
from openai import OpenAI

# --- Config logging ---
logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")

# --- API key check ---
api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
    print("ERROR: Set OPENAI_API_KEY in your environment.", file=sys.stderr)
    sys.exit(1)

client = OpenAI(api_key=api_key)

# --- FAQs & prompt ---
faqs = {
    "store_hours": "We are open from 9 AM to 5 PM, Monday to Friday.",
    "return_policy": "Returns are accepted within 30 days with a receipt. Items must be in original condition.",
    "contact_support": "Email us at support@example.com or call 1-800-123-4567."
}

system_prompt = """
You are a helpful FAQ chatbot for a retail store.
You can only answer based on the following FAQs:
- Store hours: {store_hours}
- Return policy: {return_policy}
- Contact support: {contact_support}

If the query doesn't match any FAQ, respond: "Sorry, I can only answer about store hours, return policy, or contact support."
""".format(**faqs)

def answer_query(user_query: str) -> str:
    logging.info(f"User query: {user_query}")
    resp = client.chat.completions.create(
        model="gpt-3.5-turbo",
        temperature=0,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_query}
        ],
    )
    response_text = resp.choices[0].message.content
    logging.info(f"Response: {response_text}")
    return response_text

if __name__ == "__main__":
    try:
        while True:
            user_input = input("Ask a question (or type 'exit' to quit): ").strip()
            if user_input.lower() == "exit":
                break
            print("Bot:", answer_query(user_input))
    except (KeyboardInterrupt, EOFError):
        print("\nBye!")
