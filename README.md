# 📊 AI Sales Intelligence & Automated Reporting

## 📌 Project Overview

AI Sales Intelligence is a Python-based business analytics application that transforms raw e-commerce sales data into meaningful business insights and management reports.

The application automates data loading, column standardization, validation, KPI calculations, AI-powered business analysis, chart generation, and PDF report creation.

## 🚀 Key Features

- Upload sales datasets in CSV and Excel formats.
- Automated column standardization and validation.
- Calculate business KPIs using Python and Pandas.
- Analyze monthly sales, products, categories, customers, regions, payments, and delivery performance.
- Generate AI-powered business insights using Google Gemini.
- Identify business risks and provide recommendations.
- Generate visual charts.
- Create downloadable PDF management reports.
- Interactive chatbot-style interface using Streamlit.

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Streamlit
- Google Gemini API
- Matplotlib
- ReportLab
- Git and GitHub

## 📂 Project Structure

```text
AI-Sales-Intelligence/
│
├── app.py
├── src/
│   ├── data_loader.py
│   ├── email_sender.py
│   ├── gemini_analysis.py
│   ├── kpi_engine.py
│   ├── llm_summary.py
│   ├── main.py
│   ├── pdf_report.py
│   └── validation.py
│
├── .gitignore
└── README.md
```

## ⚙️ Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/pujithapasupuleti20/AI-Sales-Intelligence.git
```

### 2. Navigate to the project directory

```bash
cd AI-Sales-Intelligence
```

### 3. Install dependencies

```bash
pip install pandas numpy streamlit python-dotenv google-genai matplotlib reportlab openpyxl
```

### 4. Configure API credentials

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Keep your API key private. Never upload your `.env` file.

### 5. Run the application

```bash
python -m streamlit run app.py
```

## 🔄 Project Workflow

1. Upload the e-commerce sales dataset.
2. Standardize and validate dataset columns.
3. Calculate business KPIs.
4. Prepare analytical summaries.
5. Generate AI-powered business insights.
6. Generate charts and visualizations.
7. Create a downloadable PDF management report.

## 🎯 Project Objective

To reduce manual sales reporting effort by combining data analytics, AI-powered insights, and automated report generation in a single application.

## 👩‍💻 Author

**Pujitha Pasupuleti**

GitHub: https://github.com/pujithapasupuleti20
