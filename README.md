
<!-- ===================================================== -->
<!-- AI-POWERED PERSONAL FINANCE ASSISTANT | DAY 44 -->
<!-- ===================================================== -->

<div align="center">

# 💰 AI-Powered Personal Finance Assistant

### Day 44 | Advanced Machine Learning Project

<img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=22&duration=3000&pause=1000&color=00D9FF&center=true&vCenter=true&width=750&lines=Predictive+Personal+Finance+Analytics;Monthly+Savings+Prediction;Machine+Learning+Model+Comparison;Interactive+Financial+Dashboard" alt="Typing SVG" />

<br/>

<img src="https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white" />
<img src="https://img.shields.io/badge/Machine-Learning-00D9FF?style=for-the-badge" />
<img src="https://img.shields.io/badge/Finance-Analytics-2E8B57?style=for-the-badge" />
<img src="https://img.shields.io/badge/Streamlit-Dashboard-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white" />

<br/><br/>

**A machine learning prototype for estimating monthly savings using income and household spending features.**

</div>

---

## 📌 Project Overview

AI-Powered Personal Finance Assistant is an advanced machine learning project designed to predict **monthly savings** using financial and household-related numerical features.

The project generates synthetic financial records, performs feature engineering, compares four regression algorithms, and selects the best-performing model through cross-validation.

An interactive Streamlit dashboard provides predictions, charts, and CSV downloads.

> **Important:** This is an educational ML prototype. It uses synthetic tabular data and does not process real images, text, or documents, or integrate an LLM or agent framework. It is not a connected banking or financial-advisory application.

---

## ✨ Key Features

<table>
<tr>
<td width="50%">

### 🧠 Machine Learning
- Synthetic financial dataset generation
- Feature engineering
- Four regression algorithms
- Cross-validation model selection
- Monthly savings prediction

</td>
<td width="50%">

### 📊 Financial Dashboard
- Financial input interface
- Monthly savings predictions
- Spending and savings charts
- Model comparison
- CSV download

</td>
</tr>
</table>

---

## 📥 Input Features

The model uses four numerical features to estimate monthly savings.

| Feature | Description |
|---|---|
| `income` | Total monthly income |
| `fixed_expenses` | Regular monthly expenses |
| `discretionary_spend` | Variable and optional spending |
| `dependents` | Number of financially dependent individuals |

### 🎯 Prediction Target

```python
target = "monthly_savings"
```

The model estimates monthly savings from the supplied synthetic financial features.

---

## ⚙️ Machine Learning Workflow

```mermaid
flowchart TD
    A["Synthetic Financial Data Generation"] --> B["Data Loading"]
    B --> C["Data Preprocessing"]
    C --> D["Feature Engineering"]
    D --> E["Train-Test Split"]
    E --> F["Train Regression Models"]
    F --> G["Cross-Validation"]
    G --> H["Best Model Selection"]
    H --> I["Monthly Savings Prediction"]
    I --> J["Streamlit Dashboard"]
    J --> K["Charts and CSV Export"]

    style A fill:#16213e,stroke:#00d9ff,color:#fff
    style H fill:#16213e,stroke:#7b2ff7,color:#fff
    style J fill:#16213e,stroke:#00d9ff,color:#fff
```

---

## 🤖 Model Comparison

Four regression algorithms are compared to identify the best-performing model.

| Algorithm | Model Type | Objective |
|---|---|---|
| Linear Regression | Linear | Baseline prediction |
| Random Forest | Ensemble | Nonlinear relationships |
| Extra Trees | Ensemble | Randomized tree learning |
| Gradient Boosting | Boosting | Sequential error reduction |

**Model selection:** Cross-validation is used to select the best-performing regression model.

> Actual model scores depend on the generated synthetic dataset and execution results. No performance values are assumed.

---

## 📊 Evaluation Metrics

| Metric | Purpose |
|---|---|
| MAE | Average absolute prediction error |
| MSE | Average squared prediction error |
| RMSE | Prediction error in savings units |
| R² Score | Explained variance |

---

## 🖥️ Dashboard Preview

<div align="center">

<img src="https://placehold.co/1000x500/0d1117/00d9ff?text=AI-Powered+Personal+Finance+Dashboard" width="95%" alt="Dashboard preview placeholder" />

**Interactive Personal Finance Dashboard**

</div>

> Replace this placeholder with an actual screenshot of your running Streamlit application.

---

## 📁 Project Structure

```text
AI-Powered-Personal-Finance-Assistant/
│
├── app.py
├── main.py
├── requirements.txt
├── LICENSE
├── .gitignore
│
├── outputs/
│
└── src/
    ├── __init__.py
    ├── generate_data.py
    ├── data_loader.py
    └── model.py
```

---

## 🚀 Installation & Execution

### 1. Clone the repository

```bash
git clone https://github.com/Divya-techie-cmd/AI-Powered-Personal-Finance-Assistant.git
```

### 2. Navigate to the project

```bash
cd AI-Powered-Personal-Finance-Assistant
```

### 3. Create a virtual environment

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

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Execute the ML pipeline

```bash
python main.py
```

### 6. Launch the Streamlit dashboard

```bash
streamlit run app.py
```

---

## 🛠️ Technology Stack

<div align="center">

<img src="https://skillicons.dev/icons?i=python,numpy,sklearn,matplotlib&theme=dark" />

<br/><br/>

<img src="https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white" />
<img src="https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy&logoColor=white" />
<img src="https://img.shields.io/badge/Scikit--Learn-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white" />
<img src="https://img.shields.io/badge/Matplotlib-11557C?style=for-the-badge&logo=plotly&logoColor=white" />
<img src="https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white" />

</div>

---

## 🎯 Learning Objectives

- Understand regression-based financial prediction.
- Generate and prepare synthetic financial datasets.
- Perform feature engineering on household spending variables.
- Compare multiple machine learning algorithms.
- Apply cross-validation for model selection.
- Build interactive financial dashboards using Streamlit.
- Visualize predictions and export results.

---

## ⚠️ Project Scope & Limitations

- Uses synthetic tabular financial data.
- Predicts monthly savings from four numerical features.
- Does not connect to real bank accounts or financial APIs.
- Does not process receipts, invoices, or financial documents.
- Does not integrate LLMs, RAG, or agent frameworks.
- Does not provide personalized investment or financial advice.
- Predictions are intended for educational experimentation, not real financial decisions.

---

## 👨‍💻 Author

<div align="center">

### Divytosh Upadhyay

**AI Engineer | Machine Learning | Data Science | Data Analytics**

<a href="https://github.com/Divya-techie-cmd">
<img src="https://img.shields.io/badge/GitHub-Divya--techie--cmd-181717?style=for-the-badge&logo=github" />
</a>

<a href="https://linkedin.com/in/divytosh-upadhyay-250387290">
<img src="https://img.shields.io/badge/LinkedIn-Connect-0A66C2?style=for-the-badge&logo=linkedin" />
</a>

</div>

---

<div align="center">

### ⭐ If you find this project useful, consider giving it a star!

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:00D9FF,100:7B2FF7&height=120&section=footer" width="100%" />

</div>
