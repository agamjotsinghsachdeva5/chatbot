import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.messages import AIMessage,HumanMessage,SystemMessage

load_dotenv()

api_key = os.getenv("OPENROUTER_API_KEY")

model = ChatOpenAI(
    model=os.getenv("OPENROUTER_MODEL", "openai/gpt-4o-mini"),
    api_key=api_key,
    base_url="https://openrouter.ai/api/v1",max_completion_tokens=50
)

def run():
    chat_history = []

    while True:
        user_input = input("You: ")
        if user_input.strip().lower() == "q":
            break

        chat_history.append(HumanMessage(content=user_input))
        result = model.invoke(chat_history).content
        chat_history.append(AIMessage(content=result))
        print("AI:", result)


if __name__ == "__main__":
    run()
