# Error Analysis — Portfolio Builder AI

During testing, the following weak points were identified across the 10 test runs. Each issue
was reviewed to understand its cause and what could be improved.

| # | Test Case | Problem Found | Possible Reason | Fix Applied / Suggested |
|---|---|---|---|---|
| 1 | Helmet Detection | README's "How It Works" section became overly long and repetitive in places | The prompt did not set a strict length limit for this section | Add an explicit word/line limit to the README prompt for the "How It Works" section |
| 2 | Fashion-MNIST | Model occasionally introduced small factual inconsistencies (e.g. slightly altered metric names) not present in the original description | Phi-3 Mini sometimes "elaborates" beyond the given input | Instruct the prompt to strictly use only facts provided, with no invented details |
| 3 | Sales Dashboard | LinkedIn post hashtags were generic (#Python, #DataScience) rather than highly specific | Hashtag guidance in the prompt was too broad | Ask the model to include at least 2 niche/specific hashtags tied to the exact tools used |
| 4 | Grocery Billing System | Skill Extractor listed very basic/obvious skills for a simple project, feeling padded | Short, simple project descriptions give the model little to work with | Add a fallback instruction: if the project is simple, keep the skill list shorter instead of padding it |
| 5 | HTML Quiz App | Review section sometimes repeated praise instead of giving a genuinely actionable improvement | Reviewer prompt did not strongly enforce "must suggest one concrete fix" | Reworded reviewer prompt to require a specific, non-generic improvement every time |

## Suggested Improvements

1. **Add stricter length limits** in prompts (especially README and LinkedIn post) to avoid overly long or repetitive sections.
2. **Add a "use only given facts" instruction** across all prompts to reduce the model inventing extra details not present in the user's input.
3. **Make hashtag generation more specific** by asking the model to tie at least some hashtags directly to the named tools/technologies.
4. **Scale skill list length to project complexity** instead of always generating a fixed-length list.
5. **Enforce actionable, non-repetitive review feedback** by rewording the reviewer prompt to always require one specific, concrete suggestion.
6. **Consider adding memory-based context** in future iterations, where the agent references the user's previously saved projects to keep tone/style consistent across a portfolio.