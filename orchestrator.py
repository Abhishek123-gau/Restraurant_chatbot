import asyncio
import re
from llm import model_output
from tools import cancel_order, send_mail

memory = []

async def orchestration():
    while True:
        query = input("Homoshapian: ")

        if query.lower() in ["exit", "quit"]:
            print("Goodbye!")
            break

        # memory.append({'role': 'user', 'content': query})

        llm_output = model_output(query, memory)
        memory.append({'role': 'user', 'content': query})

        memory.append({'role': 'assistant', 'content': str(llm_output)})

        print(f"LLM Output: {llm_output}")

        # SEND MAIL FLOW
        # if re.search(r"\bsend\b", query, re.IGNORECASE):
        if llm_output.order_id is not None:
            print("Cancelling order...")
            await cancel_order(llm_output.order_id)
            memory.append({'role': 'assistant', 'content': f"Order cancelled: {llm_output.order_id}"})
        else:
            print("Please provide the order_id.")
            memory.append({'role': 'assistant', 'content': "Please provide the order_id."})

        if llm_output.email_id is None:
            print("Please provide a valid email_id")
            memory.append({'role': 'assistant', 'content': "Please provide a valid email_id"})
            continue
        try:
            await send_mail(llm_output.email_id)
            print("Mail sent successfully")
        except Exception as e:
            print(f"Error sending mail: {e}")
        continue  # 🔥 prevent falling into cancel logic

        # CANCEL ORDER FLOW
        

if __name__ == "__main__":
    asyncio.run(orchestration())