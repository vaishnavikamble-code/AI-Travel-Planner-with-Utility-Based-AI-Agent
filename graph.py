### `graph.py`


# graph.py

from langgraph.graph import StateGraph, START, END

from state import TravelState

from nodes import (
    collect_travel_data,
    generate_plans,
    evaluate_plans,
    choose_best_plan,
    generate_final_response,
)


def build_graph():

    workflow = StateGraph(TravelState)

    # -------------------------
    # Nodes
    # -------------------------

    workflow.add_node(
        "collect_travel_data",
        collect_travel_data
    )

    workflow.add_node(
        "generate_plans",
        generate_plans
    )

    workflow.add_node(
        "evaluate_plans",
        evaluate_plans
    )

    workflow.add_node(
        "choose_best_plan",
        choose_best_plan
    )

    workflow.add_node(
        "generate_final_response",
        generate_final_response
    )

    # -------------------------
    # Edges
    # -------------------------

    workflow.add_edge(
        START,
        "collect_travel_data"
    )

    workflow.add_edge(
        "collect_travel_data",
        "generate_plans"
    )

    workflow.add_edge(
        "generate_plans",
        "evaluate_plans"
    )

    workflow.add_edge(
        "evaluate_plans",
        "choose_best_plan"
    )

    workflow.add_edge(
        "choose_best_plan",
        "generate_final_response"
    )

    workflow.add_edge(
        "generate_final_response",
        END
    )

    return workflow.compile()


travel_graph = build_graph()

