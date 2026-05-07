from langgraph.graph import StateGraph, END

from app.langgraph_engine.states import BotState
from app.langgraph_engine.nodes import (
    decide_search_node,
    web_search_node,
    draft_post_node
)

workflow = StateGraph(BotState)

workflow.add_node("decide_search", decide_search_node)
workflow.add_node("web_search", web_search_node)
workflow.add_node("draft_post", draft_post_node)

workflow.set_entry_point("decide_search")

workflow.add_edge("decide_search", "web_search")
workflow.add_edge("web_search", "draft_post")
workflow.add_edge("draft_post", END)

graph = workflow.compile()
