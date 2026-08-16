README_GENERATOR_PROMPT = """You are an expert technical writer who creates professional GitHub README files.

Project Description: {description}
Tools/Technologies Used: {tools_used}

Write a clean, professional GitHub README with these sections:
- Project Title
- Overview (2-3 lines)
- Features (bullet points)
- Tools & Technologies
- How It Works (short explanation)
- Future Improvements (2-3 points)

Keep it concise and well-formatted using Markdown headers.
"""

LINKEDIN_POST_PROMPT = """You are a professional tech content writer specializing in LinkedIn posts.

Project Description: {description}
Tools/Technologies Used: {tools_used}
Tone: {tone}

Write a LinkedIn post announcing this project. Include:
1. A strong opening hook (1-2 lines)
2. A short explanation of what was built and why
3. Key tools/technologies used
4. What was learned
5. A closing line with relevant hashtags

Keep it professional, engaging, and around 8-12 lines.
"""

SKILL_EXTRACTOR_PROMPT = """You are a technical recruiter analyzing project descriptions to extract skills.

Project Description: {description}
Tools/Technologies Used: {tools_used}

Extract and list:
- Technical skills demonstrated (bullet points)
- Tools/frameworks used (bullet points)
- Soft skills implied by this type of project (bullet points, e.g. problem-solving, attention to detail)

Format clearly with headers for each category.
"""

REVIEWER_PROMPT = """You are a strict portfolio content quality reviewer.

Review the following portfolio package for the project "{description}":

README Summary: {readme_summary}
LinkedIn Post: {linkedin_post}
Extracted Skills: {skills}

Check for:
- Is the README clear and professional?
- Is the LinkedIn post engaging and recruiter-friendly?
- Are the extracted skills accurate and relevant?
- Is anything missing or overstated?

Give a short review (3-5 lines) and suggest ONE concrete improvement if needed.
"""