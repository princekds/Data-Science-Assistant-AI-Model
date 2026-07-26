# 🤖 AI Data Science Assistant

<p align="center">
  <strong>An AI-powered Data Science Assistant built with Streamlit, LangChain, Ollama, and Llama 3.1.</strong>
</p>

<p align="center">
  Upload your CSV dataset, perform Exploratory Data Analysis (EDA), and ask natural language questions about your data—all while keeping everything local on your machine.
</p>

---

## ✨ Features

* 📂 Upload CSV datasets
* 👀 Interactive dataset preview
* 📊 Dataset information (rows, columns, data types)
* 🧹 Missing value analysis
* 📈 Descriptive statistics
* 🤖 AI-powered question answering using a local LLM
* 🔒 Fully local execution—your data never leaves your computer
* ⚡ Reuses the AI agent for better performance across multiple questions

---

## 🛠️ Tech Stack

| Technology                 | Purpose                     |
| -------------------------- | --------------------------- |
| **Python**                 | Programming Language        |
| **Streamlit**              | Interactive Web Application |
| **Pandas**                 | Data Processing & Analysis  |
| **LangChain**              | AI Agent Framework          |
| **LangChain Experimental** | Pandas DataFrame Agent      |
| **Ollama**                 | Local LLM Runtime           |
| **Llama 3.1 (8B)**         | Language Model              |

---

## 📸 Application Preview

> Add screenshots inside the `screenshots/` folder and update the paths below.

### Dashboard

```text
screenshots/dashboard.png
```

### Dataset Analysis

```text
screenshots/eda.png
```

### AI Assistant

```text
screenshots/ai_chat.png
```

---

## 🏗️ Project Structure

```text
AI-Data-Science-Assistant/
│
├── app.py
├── README.md
├── requirements.txt
├── .gitignore
│
├── sample_data/
│   └── sample.csv
│
├── screenshots/
│   ├── dashboard.png
│   ├── eda.png
│   └── ai_chat.png
│
└── docs/
    └── architecture.png
```

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/<your-username>/AI-Data-Science-Assistant.git

cd AI-Data-Science-Assistant
```

---

### 2. Create a virtual environment

**Windows**

```bash
python -m venv .venv

.venv\Scripts\activate
```

**macOS / Linux**

```bash
python3 -m venv .venv

source .venv/bin/activate
```

---

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

### 4. Install Ollama

Download and install Ollama from:

https://ollama.com

---

### 5. Download the model

```bash
ollama pull llama3.1:8b
```

---

### 6. Verify the model

```bash
ollama list
```

Expected output:

```text
NAME
llama3.1:8b
```

---

### 7. Run the application

```bash
streamlit run app.py
```

The application will open automatically in your browser.

---

## 🚀 How It Works

1. Upload a CSV dataset.
2. Explore the dataset preview.
3. Review dataset information.
4. Inspect missing values.
5. Analyze descriptive statistics.
6. Ask questions in natural language.
7. Receive AI-generated insights powered by Llama 3.1.

---

## 🧠 Example Questions

You can ask questions such as:

* Which columns contain missing values?
* Summarize this dataset.
* What are the numerical columns?
* Show me interesting patterns.
* Which column has the highest average value?
* Are there duplicate rows?
* Suggest data cleaning steps.
* Explain the dataset like I'm a beginner.

---

## 🏛️ Architecture

```text
                 User
                   │
                   ▼
          Streamlit Web Interface
                   │
                   ▼
          Pandas Data Processing
                   │
                   ▼
       LangChain Pandas Data Agent
                   │
                   ▼
      Ollama (Llama 3.1 : 8B Model)
                   │
                   ▼
          AI Generated Response
                   │
                   ▼
                 User
```

---

## 🔒 Privacy

One of the main goals of this project is privacy.

* No cloud APIs
* No external data uploads
* No OpenAI API required
* Runs completely on your local machine
* Your datasets remain under your control

---

## ⚠️ Important Note

This application uses LangChain's Pandas DataFrame Agent with:

```python
allow_dangerous_code=True
```

This enables the agent to execute Python code for dataframe analysis.

**Only use this application with trusted datasets in a trusted local environment.**

---

## 🚧 Future Improvements

* 📊 Interactive Plotly visualizations
* 💬 Chat-style conversation interface
* 🧠 Conversation memory
* 📑 Automated EDA reports
* 📈 Correlation heatmaps
* 🤖 Machine Learning model training
* 📥 Download cleaned datasets
* 📄 PDF report generation
* ☁️ Cloud deployment support

---

## 🤝 Contributing

Contributions, ideas, and suggestions are welcome.

If you'd like to improve this project:

1. Fork the repository.
2. Create a new feature branch.
3. Commit your changes.
4. Open a Pull Request.

---

## 👨‍💻 Author

**Prince Kaushik**

If you found this project useful, consider giving it a ⭐ on GitHub.

---

## 📄 License

This project is licensed under the MIT License.
