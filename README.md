# 🤖 AI Daily News Agent

An AI-powered daily news agent built with **Python and Google Gemini** that automatically fetches the latest news across multiple categories and generates a concise, structured daily news briefing in Markdown.

The application uses Gemini's function-calling capabilities to retrieve news from BBC RSS feeds, organize important stories, remove duplicates, and present the results in an easy-to-read format.

## ✨ Features

- **AI-Powered News Briefings:** Uses Google Gemini to generate structured daily news summaries.
- **Multiple News Categories:** Covers four major topics:
  - 🇮🇳 India
  - 🌍 World
  - 💻 Technology
  - 💼 Business
- **Automated News Retrieval:** Fetches the latest articles through BBC RSS feeds using Feedparser.
- **Function Calling:** Allows Gemini to call a custom Python function (`search_news`) to retrieve news for different topics.
- **Smart News Organization:** Prioritizes important stories and skips duplicate coverage.
- **Concise Summaries:** Presents each story with a short headline and a one-sentence explanation.
- **Source Attribution:** Includes links to original BBC news articles.
- **News Images:** Displays available article thumbnails.
- **Model Fallback:** Uses a secondary Gemini model if the primary model encounters server errors.
- **Automatic Retry Mechanism:** Retries failed requests with increasing wait intervals.
- **Markdown Export:** Saves the generated daily briefing as a dated Markdown file.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core application development |
| Google Gemini API | AI-powered news generation |
| Google Gen AI SDK | Gemini model integration |
| Feedparser | RSS feed parsing |
| BBC RSS Feeds | News data source |
| Python Function Calling | AI-driven news retrieval |
| Markdown | News briefing formatting |

## 🏗️ System Architecture

The application follows an AI agent-based workflow.

```text
             User Runs Application
                     |
                     v
              Python News Agent
                     |
                     v
             Google Gemini API
                     |
                     v
             Function Calling
                     |
                     v
               search_news()
                     |
                     v
               Feedparser
                     |
                     v
                BBC RSS Feeds
                     |
                     v
             News Article Data
                     |
                     v
              Gemini AI Model
                     |
                     v
          Structured News Briefing
                     |
                     v
              Markdown Output
                     |
                     v
             news_YYYY-MM-DD.md
```

## 📂 Project Structure

```text
ai-daily-news-app/
│
├── app.py
├── news_agent.py# Main AI news agent
├── requirements.txt    # Project dependencies
├── .gitignore          # Git ignored files
├── README.md           # Project documentation
│
└── news_YYYY-MM-DD.md  # Generated daily news briefing
```

## ⚙️ Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/ai-daily-news-app.git
```

### 2. Navigate to the Project Directory

```bash
cd ai-daily-news-app
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

Activate the environment:

**Windows:**
```bash
venv\Scripts\activate
```

**Linux / macOS:**
```bash
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Gemini API Key

The application requires a Google Gemini API key.

1. Visit [Google AI Studio](https://aistudio.google.com/).
2. Generate an API key.
3. Configure the environment variable.

**Windows PowerShell:**

```powershell
$env:GEMINI_API_KEY="your_api_key"
```

**Linux / macOS:**

```bash
export GEMINI_API_KEY="your_api_key"
```

Never commit your API key to GitHub.

### 6. Run the Application

```bash
python news_agent.py
```

The application will:

1. Initialize the Gemini client.
2. Identify the current date and configured news topics.
3. Allow Gemini to call the `search_news()` function.
4. Retrieve news from the relevant BBC RSS feeds.
5. Generate a structured news briefing.
6. Print the briefing in the terminal.
7. Save the briefing into a Markdown file.

## 📦 Dependencies

Add the following to `requirements.txt`:

```txt
google-genai
feedparser
```

Install dependencies using:

```bash
pip install -r requirements.txt
```

## 🧠 How the AI Agent Works

### 1. News Retrieval

The `search_news()` function retrieves articles from BBC RSS feeds for the requested topic.

It extracts:
- Article title
- Summary
- Publication date
- Article URL
- Available thumbnail image

### 2. AI Function Calling

Google Gemini receives the available news retrieval function as a tool.

Instead of manually fetching every category, Gemini can decide when to invoke the function to collect the required news.

### 3. News Processing

The Gemini model organizes the retrieved information by:
- Categorizing news stories.
- Prioritizing important developments.
- Removing duplicate stories.
- Generating concise summaries.
- Preserving original article links.

### 4. Model Reliability

The application includes:
- Primary and backup Gemini model configuration.
- Retry handling for server errors.
- Increasing retry intervals of 10, 30, and 60 seconds.

### 5. Markdown Generation

The final briefing is printed in the terminal and saved automatically using the current date.

Example filename:

```text
news_2026-12-31.md
```

## 🔧 Customization

### Change News Categories

Modify the `TOPICS` list in `news_agent.py`:

```python
TOPICS = [
    "India",
    "World",
    "Technology",
    "Business"
]
```

### Add More RSS Sources

Modify the `FEEDS` dictionary to include additional RSS feed URLs.

### Configure Gemini Models

Modify the `MODELS` list to change the primary and backup models.

## 🚀 Future Enhancements

- Build a Streamlit-based interactive dashboard.
- Add more trusted news sources.
- Implement AI-powered sentiment analysis.
- Generate personalized news recommendations.
- Add automatic daily news scheduling.
- Integrate text-to-speech for audio news briefings.
- Add email delivery of daily news summaries.
- Store historical news briefings.
- Implement topic-based search and filtering.

## 🎯 Project Objective

The goal of this project is to demonstrate how AI agents can automate information retrieval and transform raw news data into meaningful, organized, and easy-to-consume daily briefings.

It combines LLMs, function calling, external data sources, and Python automation to create a practical AI-powered news assistant.

## 👨‍💻 Author

**Vishal Singh**

GitHub: [Your GitHub Profile](https://github.com/vshl2706)

---

⭐ If you find this project useful, consider giving it a star!
