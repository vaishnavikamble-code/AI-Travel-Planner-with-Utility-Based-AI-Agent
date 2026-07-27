# utility.py

from typing import Dict, List


class UtilityCalculator:
    """
    Calculates the utility score for each travel plan.
    """

    def __init__(self):
        # Weightage for each factor
        self.weights = {
            "budget": 0.35,
            "hotel": 0.25,
            "weather": 0.20,
            "attractions": 0.10,
            "preference": 0.10,
        }

    def budget_score(self, user_budget: int, estimated_cost: int) -> float:
        """
        Higher score if trip cost is within budget.
        """

        if estimated_cost <= user_budget:
            return 100

        diff = estimated_cost - user_budget
        score = max(0, 100 - (diff / user_budget) * 100)

        return round(score, 2)

    def hotel_score(self, rating: float) -> float:
        """
        Convert hotel rating (5-star scale) to 100.
        """

        return round((rating / 5) * 100, 2)

    def weather_score(self, weather: Dict) -> float:
        """
        Weather score is already provided by tool.
        """

        return weather.get("score", 80)

    def attraction_score(self, attractions: List[str]) -> float:
        """
        More attractions -> higher score
        """

        count = len(attractions)

        if count >= 5:
            return 100

        if count == 4:
            return 90

        if count == 3:
            return 80

        if count == 2:
            return 60

        return 40

    def preference_score(self, preference: str, attractions: List[str]) -> float:
        """
        Match user preference with attractions.
        """

        preference = preference.lower()

        keywords = {
            "beach": [
                "beach",
                "sea"
            ],
            "nature": [
                "waterfall",
                "valley",
                "forest",
                "mountain"
            ],
            "history": [
                "fort",
                "palace",
                "museum",
                "temple"
            ],
            "adventure": [
                "trek",
                "rafting",
                "ski",
                "camp"
            ]
        }

        if preference not in keywords:
            return 70

        for attraction in attractions:
            attraction = attraction.lower()

            for keyword in keywords[preference]:
                if keyword in attraction:
                    return 100

        return 60

    def calculate(
        self,
        user_budget: int,
        estimated_cost: int,
        hotel_rating: float,
        weather: Dict,
        attractions: List[str],
        preference: str,
    ) -> float:

        budget = self.budget_score(user_budget, estimated_cost)

        hotel = self.hotel_score(hotel_rating)

        weather_score = self.weather_score(weather)

        attraction = self.attraction_score(attractions)

        preference_score = self.preference_score(
            preference,
            attractions
        )

        utility = (
            budget * self.weights["budget"]
            + hotel * self.weights["hotel"]
            + weather_score * self.weights["weather"]
            + attraction * self.weights["attractions"]
            + preference_score * self.weights["preference"]
        )

        return round(utility, 2)


utility_calculator = UtilityCalculator()
