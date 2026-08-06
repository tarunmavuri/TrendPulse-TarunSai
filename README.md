# 📰 TrendPulse – Hacker News Trend Categorizer

![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)
![Status](https://img.shields.io/badge/Status-Completed-success)
![License](https://img.shields.io/badge/License-MIT-green)

## 📌 Overview

TrendPulse is a Python-based data collection project that fetches trending stories from the **Hacker News API**, automatically classifies them into predefined categories using keyword matching, and stores the collected data in JSON format for further analysis.

The project combines stories from multiple Hacker News feeds, removes duplicates, categorizes articles based on their titles, and collects up to **25 stories per category**.

---

## ✨ Features

- Fetches stories from multiple Hacker News feeds
  - Top Stories
  - New Stories
  - Best Stories
- Removes duplicate story IDs
- Automatically categorizes news using keyword matching
- Collects important metadata including:
  - Story ID
  - Title
  - Category
  - Score
  - Number of Comments
  - Author
  - Collection Timestamp
- Stores data as formatted JSON
- Displays category-wise statistics
- Converts data into a Pandas DataFrame for analysis

---

## 📂 Project Structure

```
TrendPulse/
│
├── data/
│   └── trends_YYYYMMDD.json
│
├── trendpulse.py
│
├── README.md
│
└── requirements.txt
```

---

## 🛠 Technologies Used

- Python 3
- Requests
- Pandas
- NumPy
- JSON
- Hacker News Firebase API

---

## 📦 Installation

Clone the repository

```bash
git clone https://github.com/yourusername/TrendPulse.git

cd TrendPulse
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

## ▶ Running the Project

Simply execute

```bash
python trendpulse.py
```

The script will

- Download story IDs from Hacker News
- Fetch story details
- Categorize each story
- Save results inside the `data/` folder
- Print a summary table

---

## 📑 Categories

Stories are classified into five categories using keyword matching.

| Category | Example Keywords |
|----------|------------------|
| Technology | AI, Software, Cloud, API, GPU, LLM |
| World News | Government, Election, Climate, President |
| Sports | NBA, FIFA, League, Championship |
| Science | NASA, Research, Biology, Physics |
| Entertainment | Movie, Netflix, Music, Book |

---

## 📊 Data Collected

Each story contains the following fields.

| Column | Description |
|---------|-------------|
| post_id | Hacker News story ID |
| title | Story title |
| category | Assigned category |
| score | Story score/upvotes |
| num_comments | Number of comments |
| author | Story author |
| collected_at | Timestamp when data was collected |

Example

```json
{
    "post_id": 45678912,
    "title": "OpenAI releases new AI model",
    "category": "technology",
    "score": 421,
    "num_comments": 88,
    "author": "john_doe",
    "collected_at": "2026-08-06T22:05:31"
}
```

---

## 📈 Workflow

```
Fetch Story IDs
        │
        ▼
Download Story Details
        │
        ▼
Keyword Matching
        │
        ▼
Assign Category
        │
        ▼
Store Metadata
        │
        ▼
Export JSON
        │
        ▼
Create DataFrame
```

---

## 📁 Output

Example output

```
data/
    trends_20260806.json
```

Console output

```
Total IDs to search: 1500

technology: 25 stories
worldnews: 25 stories
sports: 25 stories
science: 25 stories
entertainment: 25 stories

Total stories collected: 125
Saved to: data/trends_20260806.json
```

---

## ⚙ How Categorization Works

The project uses a lightweight keyword-based classification system.

Example:

```
Title:
"OpenAI launches new GPU infrastructure"

↓

Contains:
AI
GPU

↓

Assigned Category:
Technology
```

If no matching keyword is found, the story is skipped.

---

## 🔮 Future Improvements

- NLP-based text classification
- Machine Learning categorization
- Sentiment Analysis
- Topic Modeling
- Interactive Dashboard
- Database Integration
- Scheduled Data Collection
- Data Visualization

---

## 📜 API Used

Hacker News Firebase API

Endpoints

```
https://hacker-news.firebaseio.com/v0/topstories.json

https://hacker-news.firebaseio.com/v0/newstories.json

https://hacker-news.firebaseio.com/v0/beststories.json

https://hacker-news.firebaseio.com/v0/item/{id}.json
```

---

## 📄 Requirements

```
requests
pandas
numpy
```

Generate automatically

```bash
pip freeze > requirements.txt
```

---

## 🚀 Example Use Cases

- Trend Monitoring
- News Analytics
- Data Science Projects
- NLP Practice
- Dashboard Development
- Real-time Data Collection
- Machine Learning Datasets

---

## 👨‍💻 Author

**Tarun Sai**

Computer Science Undergraduate

Interested in

- Artificial Intelligence
- Data Science
- Cloud Computing
- Software Development

GitHub: https://github.com/tarunmavuri

---

## ⭐ Support

If you found this project useful, consider giving it a ⭐ on GitHub.

It helps others discover the project and motivates further improvements.
