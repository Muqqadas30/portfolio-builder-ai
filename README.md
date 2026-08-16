# 🧩 Portfolio Builder AI — Local Agentic AI Assistant

A local, offline AI agent that converts any project description into a complete portfolio package — a professional GitHub README, a LinkedIn post, and an extracted list of skills — using a local LLM through Ollama. Built as part of the AIRI Team PITB AI Internship (Task 2).

## Overview

This project demonstrates a true agentic AI workflow — not just a chatbot. Given a short description of any project (a data science project, a coding project, a networking project, etc.), the agent:

1. Understands the goal
2. Plans out the steps needed
3. Calls multiple tools in sequence
4. Reviews its own output
5. Saves the final result to disk
6. Remembers past projects using local memory

## Features

- Generates a clean, professional GitHub README from a plain-text project description
- Generates a ready-to-post LinkedIn update announcing the project
- Extracts technical and soft skills demonstrated by the project
- Reviews its own output and suggests one concrete improvement
- Saves every generated package as a Markdown file
- Remembers previously generated projects using a local SQLite database

## Tools Implemented

| Tool | Purpose |
|---|---|
| README Generator | Converts the project description into a structured GitHub README |
| LinkedIn Post Generator | Writes a professional LinkedIn post about the project |
| Skill Extractor | Extracts technical, tool-based, and soft skills from the description |
| Content Reviewer | Reviews the generated package and suggests one improvement |
| File Saver | Saves the final package as a .md file (mandatory tool) |
| Memory Tool | Stores and recalls previously generated projects using SQLite |

## Tech Stack

- Python — core language
- Ollama — running the local LLM
- Phi-3 Mini — primary model (selected for reliable performance on 8GB RAM; Gemma 3:4B was also tested and produced strong output but with higher latency on this hardware)
- SQLite — local memory storage
- CLI — demo interface

## Project Structure

portfolio_agent_task2/
- app/
  - agent.py (Agent planning and workflow logic)
  - tools.py (All 6 tools)
  - memory.py (SQLite memory system)
  - prompts.py (Prompt templates)
  - demo.py (CLI demo entry point)
- outputs/
  - saved_results/ (All generated portfolio packages)
- tests/
  - test_cases.md (10 test case results)
  - error_analysis.md (Error analysis and improvements)
- screenshots/ (Setup and demo screenshots)
- report/ (Final report)
- requirements.txt
- README.md

## How to Run

1. Install Ollama from ollama.com/download and install it.

2. Pull the model:
ollama pull phi3:mini

3. Install Python dependencies:
pip install -r requirements.txt

4. Run the demo:
cd app
python demo.py

You will be prompted to enter your project description and the tools/technologies used. The agent will then generate and save a complete portfolio package.

## Example

Input: "I trained a YOLOv8 object detection model to detect safety helmet violations in construction site images, achieving a mAP@0.5 of 0.963."

Output: A full GitHub README, a LinkedIn post, an extracted skills list, and a self-review — all saved automatically to outputs/saved_results/.

## Testing

The agent was tested on 10 different project descriptions spanning computer vision, NLP, networking, and general programming domains. See tests/test_cases.md for full results and tests/error_analysis.md for identified weaknesses and improvements.

## Future Improvements

- Add a Streamlit or FastAPI-based web interface
- Add support for larger local models when hardware allows
- Reference previously saved projects in memory to keep tone consistent across a full portfolio
- Add PDF export for the generated README

## Author

Muqqadas — BS Software Engineering, Superior University Lahore
AI Internship, AIRI Team, PITB