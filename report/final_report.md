# Portfolio Builder Agent Using Local LLMs — Final Report

## 1. Project Overview

I built Portfolio Builder AI, a local Agentic AI assistant using Ollama and Phi-3 Mini. The agent takes any project description and converts it into a complete portfolio package — a professional GitHub README, a ready-to-post LinkedIn update, and an extracted list of technical and soft skills. It uses multiple tools such as a README generator, LinkedIn post generator, skill extractor, content reviewer, and file saver. The goal was to understand how agentic workflows work beyond simple chatbot responses, and to build something genuinely useful for showcasing my own projects online.

## 2. Tools and Technologies Used

Python, Ollama, Phi-3 Mini (Gemma 3:4B was also tested), local CLI interface, SQLite memory, and Markdown file saving.

## 3. Agent Workflow

The agent first understands the user's project description and the tools/technologies used. It then plans out its steps, generates a professional README, writes a LinkedIn post, extracts relevant skills, reviews the full package for quality, and saves the final result as a Markdown file — while also storing the project in memory for future reference.

## 4. Tools Implemented

- **README Generator** — converts a plain-text project description into a structured, professional GitHub README with overview, features, tools, and future improvements sections.
- **LinkedIn Post Generator** — writes a ready-to-post LinkedIn update announcing the project, including a hook, explanation, tools used, and hashtags.
- **Skill Extractor** — analyzes the project description and extracts technical skills, tools/frameworks used, and soft skills demonstrated.
- **Content Reviewer** — reviews the full generated package and suggests one concrete improvement.
- **File Saver** — saves the complete package as a Markdown file (mandatory tool).
- **Memory Tool** — stores every generated project in a local SQLite database and can recall recent projects.

## 5. Demo and Outputs

I built a CLI demo where the user enters a project description and the tools used, and the agent generates a complete portfolio package. The final output is displayed in the terminal and saved automatically as a Markdown file in `outputs/saved_results/`.

## 6. Testing

I tested the agent on 10 different project descriptions, including a YOLOv8 helmet detection project, a PyTorch Fashion-MNIST classifier, a local AI chatbot, a Tic Tac Toe game, a hospital network design, a data dashboard, a billing system, an HTML quiz app, a sentiment analysis tool, and a FastAPI image detection service. The agent performed consistently well across all domains, generating relevant and well-structured output for each. Full details are in `tests/test_cases.md`.

## 7. Error Analysis

Some outputs had minor issues — a few READMEs became overly long in the "How It Works" section, some hashtags were too generic, and the reviewer occasionally gave repetitive praise instead of a specific suggestion. I identified these issues, along with their likely causes, and proposed prompt-level fixes such as stricter length limits, a "use only given facts" instruction, and a stronger requirement for the reviewer to always suggest one concrete fix. Full details are in `tests/error_analysis.md`.

## 8. What I Learned

- Learned how to run local LLMs using Ollama, and how to choose a model based on hardware constraints.
- Learned the real difference between a chatbot and an agentic AI system — planning, tool use, and self-review.
- Learned how to design and connect multiple tools into a single automated workflow.
- Learned how prompt design directly affects output length, accuracy, and usefulness.
- Learned how to implement local memory using SQLite to persist agent state across sessions.
- Learned how to systematically test an AI agent across varied inputs and analyze its weaknesses.
- Learned how to package a Python AI project professionally for GitHub submission.

## 9. Future Improvements

- Add a Streamlit or FastAPI-based web interface for a more visual demo experience.
- Add support for larger local models when hardware allows, for even higher-quality output.
- Use memory to keep tone and style consistent across multiple projects in a user's portfolio.
- Add PDF export for the generated README and LinkedIn post.
- Add a feedback loop where the user can ask the agent to revise specific sections.

## 10. LinkedIn Post

Today, I completed AIRI Team PITB - AI Internship Task 2, where I built an end-to-end Agentic AI assistant using a local LLM through Ollama.

For this task, I developed Portfolio Builder AI, an AI agent that takes a project description and generates a complete portfolio package — a professional GitHub README, a LinkedIn post, and an extracted skills summary — all saved automatically as Markdown files.

This project helped me understand how agentic AI systems work beyond simple chatbot responses. I learned how to design an agent workflow, connect multiple tools, add memory, save outputs, test the agent across 10 different project domains, and analyze weak responses to improve prompt design.

Tools used: Python, Ollama, Phi-3 Mini, CLI, SQLite memory, Markdown, and GitHub.

Key learning: Agentic AI is not only about generating text. It is about planning, using tools, storing useful information, improving outputs, and completing tasks in a structured way.

#AgenticAI #Ollama #LocalLLM #Python #ArtificialIntelligence #AIRI #PITB #AIInternship #MachineLearning #GenerativeAI