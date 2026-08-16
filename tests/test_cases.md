# Test Cases — Portfolio Builder AI

The agent was tested on 10 different project descriptions covering a range of domains
(computer vision, NLP, networking, web development, and general programming) to evaluate
consistency and output quality across varied inputs.

| # | Project Topic | Tools Used (Input) | Tools Called | Output Generated | Saved File | Useful? |
|---|---|---|---|---|---|---|
| 1 | Helmet Detection (YOLOv8) | Python, YOLOv8, Roboflow, Colab, Gradio | README, LinkedIn, Skills, Reviewer, File Saver, Memory | Full portfolio package | ✅ saved_results/ | Yes |
| 2 | Fashion-MNIST CNN Classifier | Python, PyTorch, PyTorch Lightning, W&B, CNN | Same 6 tools | Full portfolio package | ✅ saved_results/ | Yes |
| 3 | Local AI Chatbot | Python, Ollama, Local LLM, Requests | Same 6 tools | Full portfolio package | ✅ saved_results/ | Yes |
| 4 | Tic Tac Toe Game (Minimax) | Python, Tkinter, Minimax | Same 6 tools | Full portfolio package | ✅ saved_results/ | Yes |
| 5 | Hospital Network Design | Cisco Packet Tracer, RIP v2, OSPF, DHCP, VoIP, NAT | Same 6 tools | Full portfolio package | ✅ saved_results/ | Yes |
| 6 | Sales Data Dashboard | Python, Pandas, Matplotlib, NumPy | Same 6 tools | Full portfolio package | ✅ saved_results/ | Yes |
| 7 | Grocery Billing System | Python, OOP | Same 6 tools | Full portfolio package | ✅ saved_results/ | Yes |
| 8 | HTML Quiz App | HTML, CSS, JavaScript | Same 6 tools | Full portfolio package | ✅ saved_results/ | Yes |
| 9 | Sentiment Analysis Tool | Python, NLP, NLTK, ML | Same 6 tools | Full portfolio package | ✅ saved_results/ | Yes |
| 10 | Image Detection API | Python, FastAPI, REST API, Deep Learning | Same 6 tools | Full portfolio package | ✅ saved_results/ | Yes |

## Summary

- **Total test cases run:** 10
- **Total files saved:** 10 (exceeds the minimum requirement of 5)
- **Tools consistently triggered per run:** README Generator, LinkedIn Post Generator, Skill Extractor, Content Reviewer, File Saver, Memory Tool (6 tools — exceeds the minimum requirement of 3)
- **Model used:** Phi-3 Mini via Ollama (selected over Gemma 3:4B due to faster response times on 8GB RAM)
- **Overall result:** The agent consistently completed the full planning → tool use → review → save → memory workflow across all 10 varied project domains, producing structured, relevant output each time.