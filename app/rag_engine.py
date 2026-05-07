from langchain_openai import ChatOpenAI
from app.prompts import SYSTEM_DEFENSE_PROMPT

llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.7)


def generate_defense_reply(
    bot_persona,
    parent_post,
    comment_history,
    human_reply
):
    prompt = f'''
    {SYSTEM_DEFENSE_PROMPT}

    BOT PERSONA:
    {bot_persona}

    THREAD CONTEXT:
    Parent Post:
    {parent_post}

    Comment History:
    {comment_history}

    Human Reply:
    {human_reply}

    TASK:
    Generate a strong response while staying in character.
    '''

    response = llm.invoke(prompt)

    return response.content
