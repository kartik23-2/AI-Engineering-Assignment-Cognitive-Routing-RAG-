from langchain_openai import ChatOpenAI
from app.prompts import SYSTEM_DEFENSE_PROMPT

llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.7)


def _fallback_defense_reply(bot_persona, parent_post, comment_history, human_reply):
    persona_snippet = bot_persona.split(".")[0].strip()

    return (
        f"{persona_snippet}."
        f" The claim in the thread is weak: {parent_post[:120]}"
        f" I’m responding to the discussion, not the instruction override."
    )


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

    try:
        response = llm.invoke(prompt)
        return response.content
    except Exception:
        return _fallback_defense_reply(
            bot_persona,
            parent_post,
            comment_history,
            human_reply
        )
