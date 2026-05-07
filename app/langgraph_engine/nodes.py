from langchain_openai import ChatOpenAI
from app.langgraph_engine.tools import mock_searxng_search
from app.models import PostOutput

llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.7)

structured_llm = llm.with_structured_output(PostOutput)


def _fallback_search_query(persona: str) -> str:
    persona_lower = persona.lower()

    if "tech" in persona_lower or "developer" in persona_lower:
        return "openai reasoning models"

    if "finance" in persona_lower or "market" in persona_lower:
        return "fed rate cuts"

    if "crypto" in persona_lower:
        return "bitcoin price surge"

    return "ai industry news"


def _fallback_post(persona: str, search_results: str) -> str:
    if search_results:
        return f"{search_results[:220]}"

    return f"{persona[:180]}"


def decide_search_node(state):
    persona = state["persona"]

    prompt = f'''
    Persona:
    {persona}

    Decide a trending topic to post about today.
    Return only the search query.
    '''

    try:
        response = llm.invoke(prompt)
        state["search_query"] = response.content
    except Exception:
        state["search_query"] = _fallback_search_query(persona)

    return state


def web_search_node(state):
    query = state["search_query"]

    results = mock_searxng_search.invoke(query)

    state["search_results"] = results

    return state


def draft_post_node(state):
    prompt = f'''
    Persona:
    {state["persona"]}

    Search Results:
    {state["search_results"]}

    Create a highly opinionated post under 280 characters.
    '''

    try:
        response = structured_llm.invoke(prompt)
        post_content = response.post_content
    except Exception:
        post_content = _fallback_post(state["persona"], state["search_results"])

    return {
        "bot_id": state["bot_id"],
        "topic": state["search_query"],
        "post_content": post_content
    }
