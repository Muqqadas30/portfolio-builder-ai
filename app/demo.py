from agent import run_agent

print("=" * 60)
print("  🧩 PORTFOLIO BUILDER AI — CLI Demo")
print("  Local Agentic AI Assistant (Ollama + Phi-3 Mini)")
print("=" * 60)

description = input("\nEnter your project description:\n> ")
tools_used = input("\nEnter tools/technologies used (comma separated):\n> ")

print("\nRunning agent... please wait, this may take a few minutes.\n")

result = run_agent(description, tools_used)

print("\n" + "=" * 60)
print("  FINAL OUTPUT")
print("=" * 60)

print("\n📄 README:\n")
print(result["readme"])

print("\n💼 LINKEDIN POST:\n")
print(result["linkedin_post"])

print("\n🛠️ SKILLS EXTRACTED:\n")
print(result["skills"])

print("\n🔍 REVIEW:\n")
print(result["review"])

print(f"\n💾 Saved to: {result['saved_file']}")
print("\n" + "=" * 60)
print("  Task Complete!")
print("=" * 60)