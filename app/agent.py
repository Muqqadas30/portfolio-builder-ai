from tools import (
    readme_generator,
    linkedin_post_generator,
    skill_extractor,
    content_reviewer,
    file_saver
)
from memory import init_memory, save_memory, get_recent_memory


def print_plan():
    print("\n[Agent Plan]")
    steps = [
        "1. Understand the project description and tools used.",
        "2. Generate a professional GitHub README.",
        "3. Generate a LinkedIn post about the project.",
        "4. Extract technical and soft skills from the project.",
        "5. Review the full portfolio package.",
        "6. Save the final result.",
        "7. Store the project in memory."
    ]
    for step in steps:
        print(step)
    print()


def run_agent(description, tools_used):
    init_memory()

    print(f"\n[Agent] Goal understood: Build a portfolio package for '{description}'")
    print_plan()

    readme = readme_generator(description, tools_used)
    print(f"\n[README Generated]\n{readme[:200]}...\n")

    linkedin_post = linkedin_post_generator(description, tools_used, tone="Professional")

    skills = skill_extractor(description, tools_used)

    review = content_reviewer(description, readme[:300], linkedin_post, skills)

    content_dict = {
        "readme": readme,
        "linkedin_post": linkedin_post,
        "skills": skills,
        "review": review
    }
    saved_path = file_saver(description, content_dict)

    save_memory(description, tools_used, saved_path)

    final_output = {
        "description": description,
        "tools_used": tools_used,
        "readme": readme,
        "linkedin_post": linkedin_post,
        "skills": skills,
        "review": review,
        "saved_file": saved_path
    }

    print("\n[Agent] Task complete. Final output returned.\n")
    return final_output


def show_memory():
    return get_recent_memory()