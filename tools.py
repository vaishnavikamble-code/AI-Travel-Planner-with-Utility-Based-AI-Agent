# tools.py

from langchain_core.tools import tool


@tool
def search_hotels(destination: str):
    """
    Returns a list of hotels for the destination.
    """

    data = {
        "Goa": [
            {
                "name": "Sea View Resort",
                "rating": 4.8,
                "price": 5500
            },
            {
                "name": "Ocean Paradise",
                "rating": 4.6,
                "price": 4200
            },
            {
                "name": "Budget Stay Goa",
                "rating": 4.2,
                "price": 2500
            }
        ],

        "Manali": [
            {
                "name": "Snow Valley Resort",
                "rating": 4.7,
                "price": 4800
            },
            {
                "name": "Mountain Inn",
                "rating": 4.4,
                "price": 3500
            },
            {
                "name": "Backpacker Hostel",
                "rating": 4.0,
                "price": 1800
            }
        ],

        "Jaipur": [
            {
                "name": "Royal Palace Hotel",
                "rating": 4.9,
                "price": 6000
            },
            {
                "name": "Pink City Stay",
                "rating": 4.5,
                "price": 3800
            },
            {
                "name": "Budget Palace",
                "rating": 4.1,
                "price": 2200
            }
        ]
    }

    return data.get(destination, [])


@tool
def search_attractions(destination: str):
    """
    Returns famous tourist attractions.
    """

    data = {

        "Goa": [
            "Baga Beach",
            "Calangute Beach",
            "Fort Aguada",
            "Dudhsagar Falls",
            "Anjuna Beach"
        ],

        "Manali": [
            "Solang Valley",
            "Rohtang Pass",
            "Hadimba Temple",
            "Old Manali",
            "Jogini Waterfall"
        ],

        "Jaipur": [
            "Hawa Mahal",
            "Amer Fort",
            "Nahargarh Fort",
            "Jal Mahal",
            "City Palace"
        ]
    }

    return data.get(destination, [])


@tool
def check_weather(destination: str):
    """
    Mock weather API.
    """

    weather = {

        "Goa": {
            "temperature": 31,
            "condition": "Sunny",
            "score": 95
        },

        "Manali": {
            "temperature": 18,
            "condition": "Cool",
            "score": 90
        },

        "Jaipur": {
            "temperature": 34,
            "condition": "Hot",
            "score": 75
        }
    }

    return weather.get(
        destination,
        {
            "temperature": 28,
            "condition": "Normal",
            "score": 80
        }
    )


@tool
def estimate_budget(days: int, hotel_price: int):
    """
    Estimate total trip budget.
    """

    food = 1200 * days
    transport = 3500
    hotel = hotel_price * days

    total = food + transport + hotel

    return {
        "hotel_cost": hotel,
        "food_cost": food,
        "transport_cost": transport,
        "total_cost": total
    }


TOOLS = [
    search_hotels,
    search_attractions,
    check_weather,
    estimate_budget
]
