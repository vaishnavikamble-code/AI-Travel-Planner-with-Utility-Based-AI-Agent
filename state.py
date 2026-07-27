from typing import TypedDict, List, Dict


class TravelState(TypedDict):

    # User Input
    source: str
    destination: str
    budget: int
    days: int
    preference: str

    # Data collected by tools
    hotels: List[Dict]
    attractions: List[Dict]
    weather: Dict

    # Candidate plans
    plans: List[Dict]

    # Best result
    best_plan: Dict

    # Utility score
    utility_score: float

    # Final response
    final_answer: str