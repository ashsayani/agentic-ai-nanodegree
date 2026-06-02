"""
Oil Refinery Optimization — Multi-Agent Workflow

A team of AI agents that collaborate to produce a cohesive,
multi-stage recommendation for refinery operations.

Agents:
  1. Feedstock Analyst      — analyzes raw hydrocarbon feedstock
  2. Distillation Planner   — estimates product yields from distillation
  3. Energy Market Analyst  — assesses market demand and profitability
  4. Optimizer              — recommends optimal production strategy
"""

import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")
client = OpenAI(api_key=api_key) if api_key else None


# ── Helper ───────────────────────────────────────────────────────────

def call_openai(system_prompt: str, user_prompt: str, max_tokens: int = 300) -> str:
    """Send a system + user message to the LLM and return the response text."""
    if not client:
        return "[Error] OpenAI client not initialized. Check OPENAI_API_KEY."
    try:
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
            max_tokens=max_tokens,
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        return f"[Error] LLM call failed: {e}"



# ── Agent 1: Feedstock Analyst ───────────────────────────────────────

def feedstock_analyst_agent(feedstock_name: str) -> str:
    """Analyze a hydrocarbon feedstock and describe its components and suitability."""
    print(f"\n🛢️  Agent 1 — Feedstock Analyst processing: '{feedstock_name}'")

    system_prompt = (
        "You are a petrochemical expert analyzing hydrocarbon feedstocks. "
        "Provide a concise analysis of the given feedstock, highlighting its "
        "key components and general suitability for producing valuable refined "
        "products like gasoline, diesel, and kerosene."
    )
    user_prompt = f"Analyze the feedstock: {feedstock_name}"

    result = call_openai(system_prompt, user_prompt)
    print("   ✅ Feedstock analysis complete.\n")
    return result


# ── Agent 2: Distillation Planner ────────────────────────────────────

def distillation_planner_agent(feedstock_analysis: str) -> str:
    """Suggest product allocation through the distillation tower based on feedstock analysis."""
    print("🏭 Agent 2 — Distillation Planner processing analysis...")

    system_prompt = (
        "You are a refinery distillation tower operations planner. "
        "Based on the provided feedstock analysis, estimate the potential "
        "percentage yields for major products like gasoline, diesel, and kerosene. "
        "Be realistic."
    )
    user_prompt = (
        f"Given the following feedstock analysis, estimate distillation yields:\n\n"
        f"{feedstock_analysis}"
    )

    result = call_openai(system_prompt, user_prompt)
    print("   ✅ Distillation plan complete.\n")
    return result


# ── Agent 3: Energy Market Analyst ───────────────────────────────────

def market_analyst_agent(product_list_str: str) -> str:
    """Assess current market demand and pricing for refined products."""
    print("📈 Agent 3 — Energy Market Analyst processing product list...")

    system_prompt = (
        "You are an energy market analyst. For the following list of refined "
        "products, provide a brief analysis of current market demand (high, "
        "medium, low) and general profitability trends."
    )
    user_prompt = f"Analyze the market for these refined products: {product_list_str}"

    result = call_openai(system_prompt, user_prompt)
    print("   ✅ Market analysis complete.\n")
    return result


# ── Agent 4: Production Optimizer ────────────────────────────────────

def production_optimizer_agent(distillation_plan: str, market_data: str) -> str:
    """Recommend an optimal production plan balancing yield and market needs."""
    print("⚙️  Agent 4 — Production Optimizer synthesizing recommendation...")

    system_prompt = (
        "You are a refinery production optimization expert. Your goal is to "
        "recommend a production strategy based on potential yields and current "
        "market conditions."
    )
    user_prompt = (
        f"Given the following potential distillation plan:\n"
        f"--- DISTILLATION PLAN ---\n{distillation_plan}\n--- END DISTILLATION PLAN ---\n\n"
        f"And the following market analysis:\n"
        f"--- MARKET ANALYSIS ---\n{market_data}\n--- END MARKET ANALYSIS ---\n\n"
        f"Please provide a concise recommendation on which products the refinery "
        f"should prioritize or focus on to maximize value, considering both the "
        f"potential yield and market conditions."
    )

    result = call_openai(system_prompt, user_prompt, max_tokens=400)
    print("   ✅ Optimization complete.\n")
    return result


# ── Demo ─────────────────────────────────────────────────────────────

if __name__ == "__main__":
    print("=" * 60)
    print("  OIL REFINERY OPTIMIZATION — MULTI-AGENT WORKFLOW")
    print("=" * 60)

    current_feedstock = "West Texas Intermediate Crude"
    print(f"\nProcessing feedstock: {current_feedstock}\n")

    # Stage 1: Feedstock Analysis
    analysis1 = feedstock_analyst_agent(current_feedstock)
    print(f"\n--- Feedstock Analysis ---\n{analysis1}\n")

    # Stage 2: Distillation Planning
    plan2 = distillation_planner_agent(analysis1)
    print(f"\n--- Distillation Plan ---\n{plan2}\n")

    # Stage 3: Market Analysis (pass full plan; a more advanced version
    # might parse out specific product names from plan2)
    market_info3 = market_analyst_agent(plan2)
    print(f"\n--- Market Analysis ---\n{market_info3}\n")

    # Stage 4: Production Optimization
    final_recommendation4 = production_optimizer_agent(plan2, market_info3)
    print(f"\n--- OPTIMIZED PRODUCTION RECOMMENDATION ---\n{final_recommendation4}\n")
