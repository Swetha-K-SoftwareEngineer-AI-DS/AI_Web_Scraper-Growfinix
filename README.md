# 🤖 Intelligent AI Web Scraper

An AI-powered web scraper that extracts information from websites using Large Language Models (LLMs) instead of relying on fixed HTML selectors.

Traditional web scrapers often fail when a website changes its structure or layout. This project uses Playwright to scrape webpage content and Llama 3.2 (via Ollama) to intelligently analyze and extract information based on user queries.

## 🚀 Features

* Scrape dynamic websites using Playwright
* Extract visible webpage content
* AI-powered information extraction using Llama 3.2
* User-defined extraction queries
* Streamlit web interface
* Works across different website layouts
* Fully free and open-source
* No hardcoded HTML selectors

## 🛠️ Tech Stack

* Python
* Playwright
* BeautifulSoup4
* Ollama
* Llama 3.2
* Streamlit

## 📂 Project Structure

```text
AI_Web_Scraper/
│
├── main.py
├── scraper.py
├── parser.py
├── streamlit_app.py
├── requirements.txt
├── README.md
└── .gitignore
```

## ⚙️ Installation

### 1. Clone the Repository

```bash
git clone <your-github-repository-url>
cd AI_Web_Scraper
```

### 2. Create Virtual Environment

```bash
python -m venv venv
```

### Windows

```bash
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Install Playwright Browsers

```bash
playwright install
```

### 5. Install Ollama

Download and install Ollama from:

https://ollama.com

### 6. Download Llama 3.2

```bash
ollama pull llama3.2
```

## ▶️ Run Command-Line Version

```bash
python main.py
```

Example:

```text
Enter Website URL:
https://www.python.org

What information do you want to extract?
What programming language is this website about?
```

Output:

```text
Python
```

## 🌐 Run Streamlit Web App

```bash
streamlit run streamlit_app.py
```

Open:

```text
http://localhost:8501
```

## 📸 Example Queries

* Find the website title
* Find contact information
* Find company details
* What programming language is this website about?
* Summarize the webpage
* Extract important information

## 🎯 How It Works

1. User enters a website URL.
2. Playwright downloads webpage content.
3. BeautifulSoup extracts visible text.
4. Ollama sends content to Llama 3.2.
5. AI analyzes webpage content.
6. Extracted information is returned to the user.

## 🔮 Future Improvements

* Export results to CSV
* Export results to JSON
* Screenshot capture
* Multi-page scraping
* Batch URL processing
* Advanced AI extraction templates

## 📚 Learning Outcomes

* Web Scraping with Playwright
* HTML Content Processing
* Prompt Engineering
* Large Language Model Integration
* Streamlit Application Development
* AI-Powered Information Extraction

## 👩‍💻 Author

Swetha K

Artificial Intelligence Intern – Growfinix
