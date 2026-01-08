# Water Consumption Anomaly Detection System 💧

An intelligent, full-stack system for detecting anomalies in water consumption patterns using advanced machine learning algorithms (ARIMA & K-Means/PCA).

## 🚀 Key Features

### 🧠 Intelligent Analysis
-   **ARIMA-based Anomaly Detection**: Uses time-series forecasting (ARIMA 2,1,0) to identify leaks or abnormal usage significantly deviating from the norm.
-   **Behavioral Clustering**: Implements K-Means clustering with Principal Component Analysis (PCA) to categorize users into "Low", "Medium", and "High" usage profiles.
-   **Hybrid Data Engine**:
    -   **Big Data Support**: Safely samples from massive background datasets (16M+ rows) to establish diverse baselines.
    -   **User Priority**: Prioritizes uploaded files for high-fidelity analysis (200k+ rows).

### 🖥️ Modern Dashboard
-   **Real-Time Visualization**: Interactive charts for consumption trends, anomalies, and daily patterns.
-   **Smart Ingestion**: Automatically handles CSV/Excel files, detecting column names (`flow_rate` -> `consume`) and fixing data errors (`NaT`, split dates).
-   **Export Capabilities**: Download detailed CSV reports of detected anomalies.

## 🛠️ Technology Stack
| Component | Technology |
|-----------|------------|
| **Backend** | Python 3.9+, FastAPI (Async) |
| **ML Models** | Statsmodels (ARIMA), Scikit-Learn (K-Means), Pandas |
| **Frontend** | Vanilla JS (ES6), HTML5, CSS3 (Glassmorphism) |
| **Visualization** | Chart.js |
| **Data Processing** | NumPy, Glob, Reservoir Sampling |

## ⚙️ Installation & Setup

1.  **Clone the Repository**
    ```bash
    git clone https://github.com/sanddy001/water-project.git
    cd water-project
    ```

2.  **Install Dependencies**
    ```bash
    pip install -r backend/requirements.txt
    ```

3.  **Run the System**
    ```bash
    # Windows
    run_project.bat

    # Mac/Linux
    ./run_project.sh
    ```

4.  **Access the Dashboard**
    -   Open `http://localhost:8001` in your browser.

## 📊 Usage Guide

1.  **Upload Data**: Go to the **Upload** tab. Drag & drop any water meter data (CSV/Excel). The system automatically fixes formatting.
2.  **Run Analysis**: The system will auto-trigger the ML pipeline.
    -   **Anomalies Tab**: View detected leaks. Click **"Export CSV"** to save the report.
    -   **Clustering Tab**: See how device behaviors group together.
3.  **Simulation**: Use "Connect Meter" to simulate a live data stream for testing.

## 📂 Project Structure
```
water-project/
├── backend/
│   ├── app/
│   │   ├── main.py              # FastAPI Entry Point (Endpoints)
│   │   └── core/
│   │       ├── preprocessing.py  # Data Cleaning & Normalization
│   │       └── models/          # ML Model Definitions
│   └── datasets/                # Data Storage (Gitignored large files)
├── frontend/
│   ├── index.html               # Main Dashboard UI
│   ├── css/style.css            # Custom Styling
│   └── js/app.js                # Frontend Logic & Chart Rendering
└── run_project.bat              # One-click startup script
```

## 📝 Authors
**Santosh Reddy** - *Major Project Submission*
