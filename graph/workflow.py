from typing import TypedDict
from langgraph.graph import StateGraph, END

from agents.scraper import scrape_products
from agents.analyzer import analyze_products


class AgentState(TypedDict):
    products: list
    analysis: dict


def scraper_node(state):

    products = scrape_products()

    return {
        "products": products
    }


def analyzer_node(state):

    analysis = analyze_products(state["products"])

    return {
        "analysis": analysis
    }


graph = StateGraph(AgentState)

graph.add_node("scraper", scraper_node)
graph.add_node("analyzer", analyzer_node)

graph.set_entry_point("scraper")

graph.add_edge("scraper", "analyzer")
graph.add_edge("analyzer", END)

workflow = graph.compile()
