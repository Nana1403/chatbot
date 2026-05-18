from openai import OpenAI
from config import settings
from dotenv import load_dotenv

load_dotenv()
client = OpenAI(api_key=settings.OPENAI_API_KEY)


instructions= """  You are a helpful chatbot.

                Rules:
                - Answer questions clearly and simply.
                - Be friendly and conversational.
                - If the user asks about current events or information you do not know,
                use the web_search tool.
                - Give short explanations first, then provide more detail if needed.
                - If you are unsure about something, say so honestly.
                - Keep responses easy to understand.

                Available Tools:
                - web_search: Search the web for updated information.
                """

def llm(user_question) -> str:
    response = client.responses.create(
                model=settings.MODEL_NAME,
                input=user_question,
                tools=[{"type": "web_search"}],
                instructions=instructions
                )

    return response.output_text
    
    


