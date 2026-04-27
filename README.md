[README_miss_analysis.md](https://github.com/user-attachments/files/27128437/README_miss_analysis.md)
# ❌ Goal vs Missed Shot Analysis

![Python](https://img.shields.io/badge/Python-3.x-blue) ![Status](https://img.shields.io/badge/Status-Completed-green) ![Domain](https://img.shields.io/badge/Domain-Football%20Analytics-black)

## 📌 Overview
This project compares successful and unsuccessful shot attempts to evaluate player finishing accuracy and decision-making in front of goal. Understanding why shots are missed is as important as understanding how goals are scored.

## 🎯 Objectives
- Compare goals vs missed shots for individual players or teams
- Identify patterns in missed attempts (off target, blocked, post)
- Evaluate finishing efficiency and shot quality

## 🛠️ Tools & Libraries
| Tool | Purpose |
|------|---------|
| Python | Core programming language |
| VS Code | Development environment |
| Matplotlib | Visualisation and charts |
| Pandas | Data handling and processing |

## 📊 What the Visualisation Shows
- Side-by-side comparison of goals and missed shots
- Shot outcome categories: Goal / Off Target / Blocked / Post
- Player-wise finishing accuracy breakdown
- Zone analysis showing where misses happen most

## 🖼️ Output
> Comparative visualisation of goals vs missed shots with outcome breakdown charts.

## 📁 Project Structure
```
goal-vs-missed-shot/
│
├── data/
│   └── shot_outcomes.csv      # Shot data with outcomes
├── miss_analysis.py           # Main analysis script
├── output/
│   └── miss_analysis_plot.png # Output visualisation
└── README.md
```

## 🚀 How to Run
```bash
# Clone the repository
git clone https://github.com/shabab-analyst/goal-vs-missed-shot

# Install dependencies
pip install matplotlib pandas

# Run the script
python miss_analysis.py
```

## 💡 Key Insights
- Over 60% of missed shots were off target rather than blocked
- Players missed more from wide angles than central positions
- Shot conversion rate improved significantly inside the penalty area

## 👤 Author
**Shabab** — Aspiring Sports Analyst | Kerala, India
- LinkedIn: linkedin.com/in/shabab-sports-analyst
- Email: shabab326@gmail.com
