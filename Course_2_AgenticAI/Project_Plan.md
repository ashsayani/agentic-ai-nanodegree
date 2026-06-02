# Project Plan: AgentsVille Trip Planner

## Overview
Build an AI trip planner that uses Chain-of-Thought prompting and ReAct agent loops to generate, evaluate, and iteratively refine a travel itinerary for AgentsVille.

## TODOs (in notebook order)

### TODO 1: API Key Configuration (Cell 4)
- Fill in the OpenAI/Vocareum API key

### TODO 2: VacationInfo Pydantic Model (Cell 8)
- Add 5 fields to `VacationInfo`: `travelers`, `destination`, `date_of_arrival`, `date_of_departure`, `budget`
- Must pass the assertions at the bottom of the cell

### TODO 3: Weather Data - Date Range (Cell 10)
- Fill in `start=` and `end=` using `vacation_info.date_of_arrival` and `vacation_info.date_of_departure`

### TODO 4: Activities Data - Date Range (Cell 11)
- Same as TODO 3: fill in `start=` and `end=` for the activities API call

### TODO 5: ITINERARY_AGENT_SYSTEM_PROMPT (Cell 14)
- **Role**: Expert travel planner / itinerary planning agent
- **Task**: Generate a day-by-day itinerary considering weather, interests, budget, at least 1 activity/day, avoid outdoor activities in rain
- **Output Format**: ANALYSIS section (step-by-step reasoning) + FINAL OUTPUT section (JSON matching `TravelPlan` schema)
- **Context**: Include weather data and activities data

### TODO 6: ACTIVITY_AND_WEATHER_ARE_COMPATIBLE_SYSTEM_PROMPT (Cell 22)
- **Role**: Weather-activity compatibility evaluator
- **Task**: Determine if an activity is safe given weather; assume compatible if uncertain; check for indoor backup options
- **Output Format**: REASONING + FINAL ANSWER (IS_COMPATIBLE or IS_INCOMPATIBLE)
- **Examples**: At least one IS_COMPATIBLE and one IS_INCOMPATIBLE example

### TODO 7: get_activities_by_date_tool Docstring (Cell 27)
- Write a docstring describing the tool's purpose, input parameters (date: str in YYYY-MM-DD format, city: str), and return type

### TODO 8: ITINERARY_REVISION_AGENT_SYSTEM_PROMPT (Cell 34)
- **Role**: Itinerary revision specialist
- **Task**: Refine itinerary using traveler feedback, run evals, fix issues, run evals again before final answer
- **Available Tools**: Dynamically list all tools with descriptions
- **Output Format**: THOUGHT + ACTION (JSON tool call format with double-braced escaping in f-string)
- **Context**: VacationInfo, TravelPlan schema, traveler feedback, weather/activities data

## Success Criteria (from Rubric)
1. ITINERARY_AGENT_SYSTEM_PROMPT: role, CoT guidance, JSON output format matching TravelPlan, context with weather+activities
2. ACTIVITY_AND_WEATHER_ARE_COMPATIBLE_SYSTEM_PROMPT: role+task, exact output format, examples
3. get_activities_by_date_tool: sufficient description + input parameter types/formats
4. ITINERARY_REVISION_AGENT_SYSTEM_PROMPT: role, task, THINK-ACT-OBSERVE cycle, tool list, ACTION JSON format, exit via final_answer_tool, run_evals_tool before final_answer_tool
5. VacationInfo Pydantic model: created properly, dates read correctly for weather/activity data
6. TravelPlan schema included in at least one system prompt
