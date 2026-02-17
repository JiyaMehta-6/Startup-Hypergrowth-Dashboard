# 🚀 Startup Hypergrowth Dashboard

A data-driven analytics project built to explore what *real startup hypergrowth* looks like.

This repository contains a complete data pipeline and an interactive Power BI dashboard designed to transform raw startup data into clear, decision-ready insights.

From ingestion to modeling to visualization — everything lives here.

---

## Preview

<img width="1187" height="676" alt="Screenshot 2026-02-17 193809" src="https://github.com/user-attachments/assets/f2ddd952-56d5-4ded-a708-dcb884dad3cd" />


<img width="1187" height="680" alt="Screenshot 2026-02-17 193855" src="https://github.com/user-attachments/assets/cfc4f7f6-3acd-49e9-a963-b06acf04bbae" />


<img width="1189" height="679" alt="Screenshot 2026-02-17 193945" src="https://github.com/user-attachments/assets/c4cf9bc4-0d88-4fc1-9fb3-00cb5d7279be" />

---

## 📊 What This Project Does

The Startup Hypergrowth Dashboard helps analyze:

- Growth velocity across time
- Funding trends and capital efficiency
- Revenue and scaling patterns
- Key performance signals of breakout startups
- Comparative performance across segments

It is designed to answer one core question:

> What separates high-growth startups from the rest?

---

## 🧱 Project Structure

Startup-Hypergrowth-Dashboard/
│
├── data/
│ ├── raw/ # Original unprocessed datasets
│ └── processed/ # Cleaned and transformed data
│
├── screenshots/ # Dashboard preview images
│
├── 01_ingest.py # Data ingestion and initial cleaning
├── 02_feature_engineering.py # Derived metrics and transformations
├── 03_dimensions.py # Dimension table creation
├── 04_create_dims.py # Final data model assembly
├── main.py # Executes full ETL pipeline
│
├── dashboard.pbix # Power BI interactive dashboard
├── pyproject.toml # Project configuration & dependencies
├── README.md # Project documentation
└── .gitignore # Git ignored files

---

## ⚙️ Tech Stack

- Python 3.8+
- Pandas & data processing libraries
- Modular ETL pipeline
- Power BI Desktop for interactive visualization

---

## 🔍 Key Highlights

- Clean, modular ETL architecture
- Feature engineering focused on growth analytics
- Structured dimensional model for reporting
- Interactive filters and drill-down capability
- Built for scalability and extension

---

## 💡 Why This Project Matters

Hypergrowth is rare.  
Understanding it requires structured data, thoughtful modeling, and clear visualization.

This project bridges raw startup data and strategic insight — turning numbers into signals, and signals into clarity.

---

**Built to explore scale. Built to visualize growth. Built to understand what makes startups explode.**

