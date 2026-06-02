"""
Program Management Knowledge Agent - Starter Code

This program demonstrates two approaches to answering program management questions:
1. Using hardcoded knowledge
2. Using an LLM API

Complete the TODOs to build your knowledge agent.
"""

from openai import OpenAI
import os
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")
client = OpenAI(api_key=api_key) if api_key else None

def get_hardcoded_answer(question):
    """
    Return answers to program management questions using hardcoded knowledge.
    
    Args:
        question (str): The question about program management
        
    Returns:
        str: The answer to the question
    """
    # TODO: Convert question to lowercase for easier matching
    question = question.lower()
    
    # TODO: Implement responses for at least 5 common program management questions
    # Include questions about: Gantt charts, Agile, sprints, critical path, and milestones
    if "gantt" in question:
        return "A Gantt chart is a bar chart that illustrates a project schedule, showing tasks along a timeline with their start and end dates, dependencies, and progress."
    elif "agile" in question and "sprint" not in question:
        return "Agile is an iterative approach to project management and software development that delivers work in small increments, emphasizing collaboration, flexibility, and continuous improvement."
    elif "sprint" in question:
        return "A sprint is a fixed time period (usually 1-4 weeks) in Agile during which a team works to complete a set of planned tasks from the product backlog."
    elif "critical path" in question:
        return "The critical path is the longest sequence of dependent tasks in a project that determines the minimum project duration. Any delay on the critical path delays the entire project."
    elif "milestone" in question:
        return "Project milestones are significant checkpoints or events that mark the completion of a major phase or deliverable, used to track progress and align stakeholders."
    
    # TODO: Add a default response for questions not in your knowledge base
    return "I don't have a hardcoded answer for that question. Try the LLM-powered answer instead."

def get_llm_answer(question):
    """
    Get answers to program management questions using an LLM API.
    
    Args:
        question (str): The question about program management
        
    Returns:
        str: The answer from the LLM
    """
    # TODO: Check if the LLM client is initialized
    if not client:
        return "LLM client not initialized. Please check your API key."

    # TODO: Implement the API call to get an answer from the LLM
    # Use a system message to specify that the LLM should act as a program management expert
    try:
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are an expert assistant specializing in program management. Provide clear and concise answers to program management questions."},
                {"role": "user", "content": question}
            ],
            max_tokens=200
        )
        return response.choices[0].message.content
    # TODO: Add error handling for API calls
    except Exception as e:
        return f"Error communicating with LLM: {str(e)}"

# Demo function to compare both approaches
def compare_answers(question):
    """Compare answers from both approaches for a given question."""
    print(f"\nQuestion: {question}")
    print("-" * 50)
    
    # TODO: Get and display the hardcoded answer
    print(f"Hardcoded Answer: {get_hardcoded_answer(question)}")
    
    # TODO: Get and display the LLM answer (or a placeholder message)
    print(f"LLM Answer: {get_llm_answer(question)}")
    
    print("=" * 50)

# Demo with sample questions
if __name__ == "__main__":
    print("PROGRAM MANAGEMENT KNOWLEDGE AGENT DEMO")
    print("=" * 50)
    
    # TODO: Create a list of sample program management questions
    sample_questions = [
        "What is a Gantt chart?",
        "Tell me about Agile methodology.",
        "What are key project milestones?",
        "What is risk management in projects?",
        "Can you explain a sprint review?"
    ]
    
    # TODO: Loop through the questions and compare answers
    for question in sample_questions:
        compare_answers(question)