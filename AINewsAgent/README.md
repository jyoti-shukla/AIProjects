# AI News Agent

A beginner-friendly Python news agent that:

1. Retrieves current top headlines from multiple countries using NewsAPI.
2. Uses NewsAPI source metadata to add source country and category.
3. Selects the 10 newest unique articles from the collected headlines.
4. Writes the result to `output/AI_News_Top10.xlsx`.

## Important

The `Source Country` column means the country associated with the news publisher/source in NewsAPI. It does **not** necessarily mean the country where the reported event happened.

## Setup

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Copy `.env.example` to `.env` and add your API key:

```text
NEWS_API_KEY=your_key_here
```

Run:

```powershell
python src\news_agent.py
```

The Excel file will be created at:

```text
output\AI_News_Top10.xlsx
```

## GitHub

Create an empty GitHub repository named `AI-News-Agent`, then:

```powershell
git init
git add .
git commit -m "Initial AI News Agent"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/AI-News-Agent.git
git push -u origin main
```

Never commit `.env` because it contains your API key.

## Next AI upgrades

Possible next versions:

- Use an LLM to classify event country separately from source country.
- Summarize each article.
- Detect duplicate stories across publishers.
- Score relevance based on user interests.
- Add sentiment/topic extraction.
- Schedule the agent to run every morning.
- Send the Excel report by email or Teams.
