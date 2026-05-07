from langchain_openai import ChatOpenAI
from app.langgraph_engine.tools import mock_searxng_search
from app.models import PostOutput

llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.7)

structured_llm = llm.with_structured_output(PostOutput)


def decide_search_node(state):
    persona = state["persona"]

    prompt = f'''
    Persona:
    {persona}

    Decide a trending topic to post about today.
    Return only the search query.
    '''

    response = llm.invoke(prompt)

    state["search_query"] = response.content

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

    response = structured_llm.invoke(prompt)

    return {
        "bot_id": state["bot_id"],
        "topic": state["search_query"],
        "post_content": response.post_content
    }
