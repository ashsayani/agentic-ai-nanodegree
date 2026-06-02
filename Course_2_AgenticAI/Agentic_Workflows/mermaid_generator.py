"""
Mermaid.js Diagram Generator

Generate Mermaid diagrams from text descriptions using the LLM,
or create them manually. Outputs a self-contained HTML file you
can open in any browser.
"""

from openai import OpenAI
import os
import webbrowser
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")
client = OpenAI(api_key=api_key) if api_key else None

HTML_TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Mermaid Diagram</title>
  <script src="https://cdn.jsdelivr.net/npm/mermaid/dist/mermaid.min.js"></script>
  <style>
    body {{ font-family: sans-serif; display: flex; justify-content: center; padding: 2rem; }}
    .mermaid {{ max-width: 100%; }}
  </style>
</head>
<body>
  <div class="mermaid">
{diagram}
  </div>
  <script>mermaid.initialize({{ startOnLoad: true }});</script>
</body>
</html>"""


def render_mermaid(diagram_code: str, output_file: str = "diagram.html", open_browser: bool = True):
    """
    Render Mermaid diagram code to a self-contained HTML file.

    Args:
        diagram_code: Valid Mermaid.js syntax
        output_file: Output HTML filename
        open_browser: Whether to open the file in the default browser
    """
    html = HTML_TEMPLATE.format(diagram=diagram_code)
    with open(output_file, "w") as f:
        f.write(html)
    print(f"Diagram saved to {output_file}")
    if open_browser:
        webbrowser.open(f"file://{os.path.abspath(output_file)}")


def generate_diagram(description: str, diagram_type: str = "flowchart") -> str:
    """
    Use the LLM to generate Mermaid diagram code from a text description.

    Args:
        description: Natural language description of the diagram
        diagram_type: Type of diagram (flowchart, sequence, gantt, classDiagram, etc.)

    Returns:
        Mermaid diagram code as a string
    """
    if not client:
        raise RuntimeError("OpenAI client not initialized. Check your OPENAI_API_KEY.")

    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[
            {
                "role": "system",
                "content": (
                    "You are a Mermaid.js diagram expert. "
                    "Return ONLY valid Mermaid.js code with no markdown fences, "
                    "no explanation, and no extra text. "
                    f"The diagram type should be: {diagram_type}."
                ),
            },
            {"role": "user", "content": description},
        ],
        max_tokens=500,
    )
    return response.choices[0].message.content.strip()


# ── Demo ──────────────────────────────────────────────────────────────
if __name__ == "__main__":
    # Example 1: Manual Mermaid code
    manual_diagram = """\
flowchart TD
    A[Start Project] --> B{Requirements Clear?}
    B -- Yes --> C[Design Phase]
    B -- No --> D[Gather Requirements]
    D --> B
    C --> E[Development]
    E --> F[Testing]
    F --> G{Bugs Found?}
    G -- Yes --> E
    G -- No --> H[Deployment]
    H --> I[Project Complete]"""

    render_mermaid(manual_diagram, "manual_diagram.html")

    # Example 2: LLM-generated diagram
    try:
        code = generate_diagram(
            "A sprint planning process: product backlog is refined, "
            "team estimates stories, sprint backlog is created, "
            "daily standups happen, sprint review, then retrospective.",
            diagram_type="flowchart",
        )
        print(f"\nGenerated Mermaid code:\n{code}\n")
        render_mermaid(code, "generated_diagram.html")
    except Exception as e:
        print(f"LLM generation skipped: {e}")
