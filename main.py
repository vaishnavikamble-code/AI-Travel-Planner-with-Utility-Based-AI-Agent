# main.py

import os
from dotenv import load_dotenv

from graph import travel_graph

load_dotenv()


def main():

    print("=" * 60)
    print("🌍 AI Utility-Based Travel Planner")
    print("=" * 60)

    source = input("Source: ")
    destination = input("Destination: ")
    budget = int(input("Budget (₹): "))
    days = int(input("Number of Days: "))
    preference = input(
        "Preference (Beach/Nature/History/Adventure): "
    )

    initial_state = {
        "source": source,
        "destination": destination,
        "budget": budget,
        "days": days,
        "preference": preference,

        "hotels": [],
        "attractions": [],
        "weather": {},

        "plans": [],

        "best_plan": {},

        "utility_score": 0.0,

        "final_answer": "",
    }

    print("\nGenerating the best travel plan...\n")

    result = travel_graph.invoke(initial_state)

    print("=" * 60)
    print("🏆 BEST TRAVEL PLAN")
    print("=" * 60)

    print(result["final_answer"])

    print("\n")
    print("=" * 60)
    print("📊 Utility Score")
    print("=" * 60)

    print(result["utility_score"])

    print("\n")
    print("=" * 60)
    print("🏨 Selected Hotel")
    print("=" * 60)

    hotel = result["best_plan"]["hotel"]

    print(f"Name   : {hotel['name']}")
    print(f"Rating : {hotel['rating']}")
    print(f"Price  : ₹{hotel['price']}/night")

    print("\n")
    print("=" * 60)
    print("💰 Budget")
    print("=" * 60)

    budget = result["best_plan"]["budget"]

    print(f"Hotel Cost      : ₹{budget['hotel_cost']}")
    print(f"Food Cost       : ₹{budget['food_cost']}")
    print(f"Transport Cost  : ₹{budget['transport_cost']}")
    print(f"Total Cost      : ₹{budget['total_cost']}")

    print("\n")
    print("=" * 60)
    print("✅ Trip Completed")
    print("=" * 60)


if __name__ == "__main__":
    main()