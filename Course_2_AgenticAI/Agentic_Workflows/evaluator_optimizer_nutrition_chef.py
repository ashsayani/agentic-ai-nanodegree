import os
from dotenv import load_dotenv
from openai import OpenAI

# Load environment variables
load_dotenv()
client = OpenAI(
    base_url = "https://openai.vocareum.com/v1",
    api_key=os.getenv("OPENAI_API_KEY"))

MAX_RETRIES = 5

# Example user constraints
RECIPE_REQUEST = {
    "base_dish": "pasta",
    "constraints": [
        "gluten-free",
        "non-vegan",
        "under 500 calories per serving",
        "high protein (>40g per serving)",
        "no coconut",
        "taste must be rated 7/10 or higher"
        "5 ingredients or less"
        "contains boneless skinless chicken breast"
    ]
}


# ── Agent 1: Recipe Creator ──────────────────────────────────────────

class RecipeCreatorAgent:
    """Creative chef agent that generates and revises recipes."""

    def create_recipe(self, recipe_request_dict, feedback=None):
        print("👨‍🍳 RecipeCreatorAgent: Crafting recipe...")

        system_prompt = (
            "You are an innovative and highly skilled chef, renowned for creating "
            "delicious recipes that also meet specific dietary and nutritional targets. "
            "You are good at interpreting user requests and also at refining your "
            "creations based on precise feedback."
        )

        base_dish = recipe_request_dict["base_dish"]
        constraints_str = ", ".join(recipe_request_dict["constraints"])

        user_prompt = (
            f"Please create a '{base_dish}' recipe that meets ALL of the following "
            f"constraints: {constraints_str}."
        )

        if feedback:
            user_prompt += (
                f"\n\nIMPORTANT: Your previous attempt had issues. Please revise the "
                f"recipe based on this specific feedback:\n{feedback}\n"
                f"Ensure all original constraints AND this feedback are addressed."
            )
        else:
            user_prompt += "\nThis is the first attempt."

        user_prompt += (
            "\n\nPlease provide: a creative name for the dish, a list of ingredients "
            "(with quantities), step-by-step instructions, an estimated calorie count "
            "per serving, an estimated protein content (grams) per serving, and a short "
            "description of its taste profile."
        )

        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
            temperature=0.8,
        )
        result = response.choices[0].message.content
        print(f"   ✅ Recipe created.\n")
        return result


# ── Agent 2: Nutrition Evaluator ─────────────────────────────────────

class NutritionEvaluatorAgent:
    """Strict nutritionist that evaluates recipes against constraints."""

    def evaluate(self, recipe_details_str, original_request_dict):
        print("🧐 NutritionEvaluatorAgent: Evaluating recipe...")

        system_prompt = (
            "You are an extremely precise nutrition and dietary compliance evaluator. "
            "Your role is to meticulously assess a given recipe against a specific set "
            "of user-defined constraints. For each constraint, you must clearly state if "
            "it 'PASSED' or 'FAILED'. If a constraint FAILED, you must provide a concise "
            "reason and an actionable suggestion for improvement. You also need to provide "
            "an overall taste rating based on the recipe description."
        )

        constraints_str = ", ".join(original_request_dict["constraints"])

        user_prompt = (
            f"RECIPE TO EVALUATE:\n{recipe_details_str}\n\n"
            f"Please evaluate the RECIPE above against EACH of the following constraints "
            f"from the original REQUEST:\n"
            f"Original Request Constraints: {constraints_str}\n\n"
            f"For each constraint, state the constraint verbatim, then write 'PASSED' or 'FAILED'. "
            f"If 'FAILED', provide a brief reason and a specific suggestion for fixing it.\n"
            f"Example for one constraint:\n"
            f"'gluten-free: PASSED'\n"
            f"'under 500 calories per serving: FAILED - Estimated 650 calories. Suggest reducing oil by half.'\n\n"
            f"After evaluating all constraints, provide a line with 'Taste Rating: [N]/10' "
            f"based on the recipe description (where N is a number).\n"
            f"Finally, on a new line, write 'Overall Status: PASSED' if ALL constraints are met "
            f"(including taste rating of 7 or higher) OR 'Overall Status: FAILED' if ANY constraint is not met."
        )

        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
            temperature=0.1,
        )
        result = response.choices[0].message.content
        print(f"   ✅ Evaluation complete.\n")
        return result


# ── Orchestrator ─────────────────────────────────────────────────────

def optimize_recipe():
    """Iteratively create and refine a recipe until it passes all constraints."""
    current_feedback = None
    recipe_creator = RecipeCreatorAgent()
    evaluator = NutritionEvaluatorAgent()

    current_recipe_str = ""
    evaluation_str = ""

    for attempt in range(MAX_RETRIES):
        print(f"\n--- Attempt {attempt + 1} of {MAX_RETRIES} ---")

        # Create or revise recipe
        current_recipe_str = recipe_creator.create_recipe(RECIPE_REQUEST, current_feedback)
        print(f"💡 Chef Proposed:\n{current_recipe_str}\n")

        # Evaluate recipe
        evaluation_str = evaluator.evaluate(current_recipe_str, RECIPE_REQUEST)
        print(f"🧐 Critic's Evaluation:\n{evaluation_str}\n")

        # Check if approved
        if "overall status: passed" in evaluation_str.lower():
            print("\n✅ Recipe Approved by Evaluator!")
            return current_recipe_str, evaluation_str, attempt + 1

        # Not approved — relay feedback for next iteration
        current_feedback = evaluation_str
        print("Recipe needs revision. Relaying feedback to Chef...")

    print(f"\n❌ Failed to meet all constraints after {MAX_RETRIES} attempts.")
    return current_recipe_str, evaluation_str, MAX_RETRIES


# ── Main ─────────────────────────────────────────────────────────────

if __name__ == "__main__":
    print("Starting AI Recipe Optimizer Workflow...")
    print(f"Request: {RECIPE_REQUEST['base_dish']} with constraints: {', '.join(RECIPE_REQUEST['constraints'])}")
    print(f"Max attempts: {MAX_RETRIES}\n")

    final_recipe, final_evaluation, attempts = optimize_recipe()

    print("\n" + "=" * 60)
    print("  RECIPE OPTIMIZATION SUMMARY")
    print("=" * 60)
    approved = "overall status: passed" in final_evaluation.lower()
    print(f"Status: {'✅ APPROVED' if approved else '❌ NOT APPROVED'}")
    print(f"Attempts: {attempts}")
    print(f"\n--- Final Recipe ---\n{final_recipe}")
    print(f"\n--- Final Evaluation ---\n{final_evaluation}")
