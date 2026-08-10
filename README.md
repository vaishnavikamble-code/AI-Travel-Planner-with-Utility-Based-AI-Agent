Here is a GitHub-ready `README.md` for your **AI Travel Planner with Utility-Based Decision Making** project.

# 🌍 AI Travel Planner with Utility-Based Decision Making

An **AI-powered Travel Planner** built with **Python, LangGraph, LangChain, and OpenAI** that demonstrates the concept of a **Utility-Based AI Agent**.

Instead of selecting the first valid travel plan, the agent generates and evaluates multiple possible plans and selects the one with the **highest utility score** based on budget, hotel quality, weather, attractions, and user preferences.

---

## 📌 Project Overview

Traditional goal-based agents focus on answering:

> **"Can I achieve the goal?"**

A utility-based agent asks:

> **"Which available option provides the best overall outcome?"**

This project applies that concept to travel planning.

The system evaluates different travel plans using a weighted utility function and recommends the plan with the highest score.

---

## 🎯 Objectives

* Build a practical **Utility-Based AI Agent**
* Generate multiple travel plans
* Evaluate different plans using multiple criteria
* Calculate a utility score
* Select the best travel plan
* Demonstrate state management using LangGraph
* Integrate LLM-based travel planning
* Create a modular AI-agent architecture

---

## 🧠 How the Utility-Based Agent Works

The agent considers multiple factors:

* 💰 Budget
* 🏨 Hotel rating
* 🌤️ Weather
* 🏝️ Attractions
* ❤️ User preferences

Each factor receives a score between `0` and `100`.

The final utility score is calculated using weighted criteria.

### Utility Function

```text
Utility Score =
    0.35 × Budget Score
  + 0.25 × Hotel Score
  + 0.20 × Weather Score
  + 0.10 × Attraction Score
  + 0.10 × Preference Score
```

The plan with the highest utility score is selected.

---

## 🏗️ System Architecture

```text
                    👤 User
                      │
                      ▼
             Travel Preferences
                      │
                      ▼
              ┌───────────────┐
              │ LangGraph     │
              │ State Graph   │
              └───────┬───────┘
                      │
                      ▼
             Collect Travel Data
                      │
             ┌────────┼────────┐
             ▼        ▼        ▼
          Hotels  Attractions Weather
             │        │        │
             └────────┼────────┘
                      ▼
              Generate Plans
                      │
                      ▼
              Evaluate Plans
                      │
                      ▼
             Utility Calculation
                      │
                      ▼
             Compare All Plans
                      │
                      ▼
              Select Best Plan
                      │
                      ▼
             Generate Final Result
                      │
                      ▼
                  👤 User
```

---

## 🔄 Agent Workflow

```text
User Input
    ↓
Collect Travel Data
    ↓
Generate Multiple Travel Plans
    ↓
Evaluate Each Plan
    ↓
Calculate Utility Score
    ↓
Rank Plans
    ↓
Select Highest Utility Plan
    ↓
Generate Final Itinerary
```

---

# 📁 Project Structure

```text
travel_utility_agent/
│
├── main.py
├── graph.py
├── state.py
├── nodes.py
├── utility.py
├── prompts.py
├── tools.py
├── requirements.txt
└── README.md
```

---

# 📄 File Descriptions

## `main.py`

Entry point of the application.

Responsible for:

* Taking user input
* Initializing the LangGraph state
* Executing the travel graph
* Displaying the final itinerary
* Displaying the utility score
* Displaying budget information

---

## `graph.py`

Defines the LangGraph workflow.

The graph connects all agent nodes:

```text
START
  ↓
collect_travel_data
  ↓
generate_plans
  ↓
evaluate_plans
  ↓
choose_best_plan
  ↓
generate_final_response
  ↓
END
```

---

## `state.py`

Defines the shared state used by LangGraph.

Example:

```python
class TravelState(TypedDict):

    source: str
    destination: str
    budget: int
    days: int
    preference: str

    hotels: List[Dict]
    attractions: List[Dict]
    weather: Dict

    plans: List[Dict]

    best_plan: Dict

    utility_score: float

    final_answer: str
```

The state allows information to flow between different nodes.

---

## `nodes.py`

Contains the individual LangGraph nodes.

Main nodes:

```text
collect_travel_data()
generate_plans()
evaluate_plans()
choose_best_plan()
generate_final_response()
```

Each node performs one stage of the AI workflow.

---

## `utility.py`

Contains the main decision-making logic.

It calculates:

```text
Budget Score
Hotel Score
Weather Score
Attraction Score
Preference Score
```

and combines them into the final utility score.

---

## `prompts.py`

Contains prompts used by the LLM.

Examples:

```text
TRAVEL_PLANNER_PROMPT
FINAL_RESPONSE_PROMPT
```

Keeping prompts separate makes the application easier to maintain and modify.

---

## `tools.py`

Contains travel-related tools.

Current implementation includes:

```text
search_hotels()
search_attractions()
check_weather()
estimate_budget()
```

The current version uses mock data for demonstration.

These tools can later be replaced with real APIs.

---

# 🛠️ Tech Stack

| Technology    | Purpose                             |
| ------------- | ----------------------------------- |
| Python        | Core programming language           |
| LangGraph     | Agent workflow and state management |
| LangChain     | LLM and tool integration            |
| OpenAI        | LLM                                 |
| Pydantic      | Data validation                     |
| python-dotenv | Environment variable management     |

---

# ⚙️ Installation

## 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/travel-utility-agent.git
```

Navigate to the project:

```bash
cd travel-utility-agent
```

---

## 2. Create Virtual Environment

### Windows

```bash
python -m venv venv
```

Activate it:

```bash
venv\Scripts\activate
```

### Linux/macOS

```bash
python3 -m venv venv
```

```bash
source venv/bin/activate
```

---

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

If `langchain_openai` is missing:

```bash
pip install langchain-openai
```

---

# 🔑 API Key Configuration

Create a `.env` file in the project root:

```env
OPENAI_API_KEY=your_openai_api_key
```

Do **not** commit your API key to GitHub.

Add this to `.gitignore`:

```text
.env
venv/
__pycache__/
*.pyc
```

---

# ▶️ Running the Project

Run:

```bash
python main.py
```

You will be asked for:

```text
Source:
Destination:
Budget (₹):
Number of Days:
Preference:
```

Example:

```text
Source: Pune
Destination: Goa
Budget (₹): 30000
Number of Days: 4
Preference: Beach
```

---

# 🧪 Example Workflow

Input:

```text
Source: Pune
Destination: Goa
Budget: ₹30,000
Days: 4
Preference: Beach
```

The system collects:

```text
Hotels
Attractions
Weather
```

Then generates multiple plans:

```text
Plan A
Plan B
Plan C
```

Each plan is evaluated.

Example:

```text
Plan A → 78.5
Plan B → 91.2
Plan C → 84.7
```

The agent selects:

```text
Plan B
```

because:

```text
91.2 > 84.7 > 78.5
```

---

# 📊 Utility-Based Decision Making

Example evaluation:

```text
                    Score     Weight
--------------------------------------
Budget               95        35%
Hotel                92        25%
Weather              90        20%
Attractions          85        10%
Preference           100       10%
```

Final score:

```text
Utility =
95 × 0.35
+ 92 × 0.25
+ 90 × 0.20
+ 85 × 0.10
+ 100 × 0.10
```

The resulting score is used to rank the travel plans.

---

# 🧩 Why LangGraph?

LangGraph is useful because the project requires a sequence of stateful operations.

```text
Input
 ↓
Data Collection
 ↓
Planning
 ↓
Evaluation
 ↓
Decision
 ↓
Final Response
```

Each node receives the current state and returns updates to that state.

This makes the workflow:

* Modular
* Traceable
* Stateful
* Easy to extend
* Suitable for agentic applications

---

# 🤖 AI Agent Concepts Demonstrated

This project demonstrates several important AI concepts:

### 1. Utility-Based Agent

Selects the action with the highest utility.

### 2. State Management

Maintains information throughout the workflow.

### 3. Decision Making

Compares multiple possible solutions.

### 4. Multi-Criteria Optimization

Considers several factors simultaneously.

### 5. Tool Usage

Uses external functions for travel information.

### 6. LLM Planning

Uses an LLM to generate candidate travel plans.

### 7. Workflow Orchestration

Uses LangGraph to coordinate different stages.

---

# 🚀 Future Improvements

The current implementation is a learning/MVP version. It can be extended into a production-grade travel agent.

### Real APIs

Replace mock data with:

* OpenWeather API
* Google Maps/Places API
* Hotel APIs
* Flight APIs
* Restaurant APIs

### Advanced AI

Add:

* Retrieval-Augmented Generation (RAG)
* Long-term memory
* User profiles
* Personalized recommendations
* Agent tool calling
* Structured LLM output

### LangGraph Features

Add:

* Conditional routing
* Retry mechanisms
* Checkpointing
* Human-in-the-loop approval
* Streaming
* Persistent state

### Frontend

Build a UI using:

```text
Streamlit
```

or

```text
React + FastAPI
```

---

# 🔐 Production Considerations

For production deployment, the following should be implemented:

* API authentication
* Input validation
* Rate limiting
* Error handling
* API retries
* Logging
* Monitoring
* Secure secret management
* Database persistence
* Cost monitoring
* LLM response validation

---

# 💼 Interview Explanation

If an interviewer asks:

### "Explain your project."

You can answer:

> I developed an AI-powered travel planner using LangGraph that implements the Utility-Based Agent architecture. The system takes the user's destination, budget, trip duration, and preferences as input. It collects travel information such as hotels, attractions, and weather, then generates multiple candidate itineraries. Each itinerary is evaluated using a weighted utility function considering budget, hotel rating, weather, attractions, and user preferences. The system ranks the candidate plans and selects the plan with the highest utility score. LangGraph manages the state and workflow between the different decision-making nodes.

---

# 🎯 Key Interview Question

### Why did you use a utility-based agent?

Because a travel planning problem usually has **multiple valid solutions**.

For example:

```text
Cheap hotel + longer travel
        VS
Expensive hotel + shorter travel
```

Both may satisfy the user's goal.

A utility-based agent can compare these trade-offs and select the option that provides the **highest overall value** according to the user's preferences.

---

# 📈 Project Learning Outcomes

By building this project, you learn:

```text
AI Agents
    ↓
Utility-Based Decision Making
    ↓
LangChain
    ↓
LangGraph
    ↓
State Management
    ↓
Tool Integration
    ↓
LLM Planning
    ↓
Multi-Criteria Optimization
    ↓
AI Engineering
```

---

# 👩‍💻 Author

**Vaishnavi Kamble**

B.Tech Computer Science Engineering

Interested in:

* Artificial Intelligence
* Machine Learning
* Generative AI
* AI Agents
* Data Science
* LangChain
* LangGraph

---

# ⭐ If You Like This Project

If this project helped you understand Utility-Based AI Agents, consider giving the repository a ⭐.

---

## 📜 License

This project is intended for educational and portfolio purposes.
