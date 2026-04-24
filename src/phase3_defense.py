from langchain_groq import ChatGroq
from src.prompts import DEFENSE_PROMPT
from src.config import GROQ_API_KEY, MODEL_NAME

llm = ChatGroq(
    groq_api_key=GROQ_API_KEY,
    model_name=MODEL_NAME
)

def generate_defense_reply(persona, parent_post, history, human_reply):

    context = f"""
Parent Post: {parent_post}

History: {history}

Human Reply: {human_reply}
"""

    prompt = DEFENSE_PROMPT.format(
        persona=persona,
        context=context
    )

    return llm.invoke(prompt).content