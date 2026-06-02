# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Overview

This is a learning repository for the Udacity "Agentic AI" NanoDegree (Course 2). It contains standalone Python scripts demonstrating agentic AI workflow patterns using the OpenAI API. There is no shared library, test suite, or build system — each script is self-contained.

## Running Scripts

```bash
# Activate the virtual environment
source Msc-venv/bin/activate

# Run any script directly
python Agentic_Workflows/<script_name>.py
```

All scripts require the `OPENAI_API_KEY` environment variable (loaded via `.env` with `python-dotenv`).

## API Configuration

Most scripts use the Vocareum-proxied OpenAI endpoint:
```python
client = OpenAI(
    base_url="https://openai.vocareum.com/v1",
    api_key=os.getenv("OPENAI_API_KEY"))
```

The older `starter.py` and `mermaid_generator.py` use the standard OpenAI client without a custom `base_url`.

## Architecture — Agentic Workflow Patterns

Each script in `Agentic_Workflows/` demonstrates a distinct pattern:

| Pattern | Script | How it works |
|---------|--------|--------------|
| **Prompt chaining** | `starter_prompt_workflow.py` | Sequential agents where each stage's output feeds the next (feedstock → distillation → market → optimizer) |
| **Parallelization** | `parallelization_pattern.py` | Multiple specialist agents run concurrently via `threading`, results merged by a summary agent |
| **Parallelization + aggregation** | `parallelization_contract_analysis.py` | Three parallel analysis agents + a final synthesis agent (fan-out/fan-in) |
| **Orchestrator-workers** | `demo_orchestrator.py`, `lab_results_interpretation_assistant.py` | An orchestrator LLM decomposes a task into typed subtasks (XML format), dispatches to specialized worker agents |
| **Routing** | `retail_intelligence.py` | LLM classifies a query, routes to the correct specialist agent; pricing queries trigger a chain of sub-agents |
| **Evaluator-optimizer loop** | `evaluator_optimizer_nutrition_chef.py` | Creator agent generates output, evaluator agent scores against constraints, loops until pass or max retries |

## Conventions

- Orchestrator patterns use XML-tagged structured output (`<analysis>`, `<tasks>`, `<task>`, `<type>`, `<description>`) parsed with regex helpers (`extract_xml`, `parse_tasks`).
- Parallel agents write results into a shared `agent_outputs` dict; `threading.Thread` is used for concurrency.
- Worker dispatch uses keyword matching on the task type string to select the correct agent class.
