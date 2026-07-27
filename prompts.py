# prompts.py

TRAVEL_PLANNER_PROMPT = """
You are an expert AI Travel Planner.

Generate THREE different travel plans.

User Details:
------------
Source: {source}
Destination: {destination}
Budget: {budget}
Days: {days}
Preference: {preference}

Each plan should contain:

1. Plan Name
2. Hotel Name
3. Estimated Hotel Cost
4. Attractions
5. Food Recommendation
6. Transportation
7. Total Estimated Cost
8. Reason why this plan is good

Return the result as structured JSON.
"""


FINAL_RESPONSE_PROMPT = """
You are an expert travel assistant.

The best travel plan has already been selected.

Plan:

{plan}

Utility Score:

{score}

Generate a professional itinerary including:

• Hotel
• Attractions
• Budget
• Daily Schedule
• Food
• Transportation
• Tips
• Why this plan was selected

Keep the response concise and well formatted.
"""