# nodes.py

import json
import os

try:
    from langchain_openai import ChatOpenAI
except ImportError:  # pragma: no cover - fallback for environments without the package
    ChatOpenAI = None

try:
    from langchain_core.output_parsers import JsonOutputParser
except ImportError:  # pragma: no cover - fallback for minimal environments
    JsonOutputParser = None

from state import TravelState
from tools import (
    search_hotels,
    search_attractions,
    check_weather,
    estimate_budget,
)
from utility import utility_calculator
from prompts import (
    TRAVEL_PLANNER_PROMPT,
    FINAL_RESPONSE_PROMPT,
)

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
llm = (
    ChatOpenAI(model="gpt-4o-mini", temperature=0.4, api_key=OPENAI_API_KEY)
    if OPENAI_API_KEY and ChatOpenAI is not None
    else None
)

parser = JsonOutputParser() if JsonOutputParser is not None else None


def _build_fallback_plans(state: TravelState):
    hotels = state.get("hotels", [])
    attractions = state.get("attractions", [])
    weather = state.get("weather", {})

    fallback_plans = []
    for index, hotel in enumerate(hotels[:3], start=1):
        plan = {
            "name": f"Plan {index} - {state['preference']} Focus",
            "hotel": hotel.get("name", "Local Stay"),
            "estimated_hotel_cost": hotel.get("price", 0) * state["days"],
            "attractions": attractions[:3] if attractions else ["Local sightseeing"],
            "food_recommendation": "Try local cuisine and budget-friendly cafes",
            "transportation": "Local taxi or metro",
            "total_estimated_cost": (hotel.get("price", 0) * state["days"]) + (1200 * state["days"]) + 3500,
            "reason": (
                f"Balanced for {state['preference']} travel with good value and comfortable stays."
            ),
            "weather_note": weather.get("condition", "Normal"),
        }
        fallback_plans.append(plan)

    if not fallback_plans:
        fallback_plans.append(
            {
                "name": "Default Budget Plan",
                "hotel": "Budget Stay",
                "estimated_hotel_cost": 0,
                "attractions": ["City tour"],
                "food_recommendation": "Budget-friendly local meals",
                "transportation": "Local transit",
                "total_estimated_cost": 0,
                "reason": "A simple starter plan for the selected destination.",
                "weather_note": "Normal",
            }
        )

    return fallback_plans


def _build_fallback_final_response(state: TravelState):
    best_plan = state.get("best_plan", {})
    hotel = best_plan.get("hotel", {})
    budget = best_plan.get("budget", {})

    hotel_name = hotel.get("name", best_plan.get("hotel", "Local Stay"))
    hotel_price = hotel.get("price", "N/A")
    total_cost = budget.get("total_cost", best_plan.get("total_estimated_cost", "N/A"))

    return (
        f"Trip Summary\n"
        f"- Destination: {state['destination']}\n"
        f"- Hotel: {hotel_name}\n"
        f"- Estimated hotel price: ₹{hotel_price}/night\n"
        f"- Total estimated cost: ₹{total_cost}\n"
        f"- Attractions: {', '.join(best_plan.get('attractions', []))}\n"
        f"- Why selected: Best fit for your budget, preference, and travel style."
    )


def collect_travel_data(state: TravelState):

    hotels = search_hotels.invoke(state["destination"])

    attractions = search_attractions.invoke(state["destination"])

    weather = check_weather.invoke(state["destination"])

    return {
        "hotels": hotels,
        "attractions": attractions,
        "weather": weather,
    }


def generate_plans(state: TravelState):

    if not llm:
        return {"plans": _build_fallback_plans(state)}

    prompt = TRAVEL_PLANNER_PROMPT.format(
        source=state["source"],
        destination=state["destination"],
        budget=state["budget"],
        days=state["days"],
        preference=state["preference"],
    )

    try:
        if parser is None:
            raise RuntimeError("Parser unavailable")
        response = llm.invoke(prompt)
        plans = parser.parse(response.content)

        if isinstance(plans, dict):
            plans = plans.get("plans", [])

    except Exception:
        plans = _build_fallback_plans(state)

    return {
        "plans": plans
    }


def evaluate_plans(state: TravelState):

    plans = state["plans"]

    hotels = state["hotels"] or [
        {
            "name": f"{state['destination']} Stay",
            "rating": 4.0,
            "price": 2500,
        }
    ]

    attractions = state["attractions"]

    weather = state["weather"]

    scored_plans = []

    for i, plan in enumerate(plans):

        hotel = hotels[min(i, len(hotels) - 1)]

        budget_data = estimate_budget.invoke(
            {
                "days": state["days"],
                "hotel_price": hotel["price"],
            }
        )

        score = utility_calculator.calculate(
            user_budget=state["budget"],
            estimated_cost=budget_data["total_cost"],
            hotel_rating=hotel["rating"],
            weather=weather,
            attractions=attractions,
            preference=state["preference"],
        )

        plan["hotel"] = hotel

        plan["budget"] = budget_data

        plan["utility_score"] = score

        scored_plans.append(plan)

    return {
        "plans": scored_plans
    }


def choose_best_plan(state: TravelState):

    plans = state["plans"]

    if len(plans) == 0:
        return {
            "best_plan": {},
            "utility_score": 0,
        }

    best = max(
        plans,
        key=lambda x: x["utility_score"]
    )

    return {
        "best_plan": best,
        "utility_score": best["utility_score"],
    }


def generate_final_response(state: TravelState):

    if not llm:
        return {
            "final_answer": _build_fallback_final_response(state)
        }

    prompt = FINAL_RESPONSE_PROMPT.format(
        plan=json.dumps(
            state["best_plan"],
            indent=2
        ),
        score=state["utility_score"],
    )

    try:
        response = llm.invoke(prompt)
        final_answer = response.content
    except Exception:
        final_answer = _build_fallback_final_response(state)

    return {
        "final_answer": final_answer
    }