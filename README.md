# 🛡️ AI-Powered Cybersecurity SOC Dashboard
A real-world SOC simulation project using Machine Learning and Streamlit.

## 🚀 Project Overview
This project is an **AI-powered Security Operations Center (SOC) simulation system** that detects cyber threats using Machine Learning and visualizes security events through an interactive dashboard.

It simulates real-world SOC environments used in companies like banks, IT firms, and cybersecurity organizations for **threat monitoring, anomaly detection, and incident analysis**.

---

## 🎯 Problem Statement
Traditional rule-based security systems fail to detect modern and evolving cyber attacks.

This project solves:
- Detection of cyber attacks (DoS, Probe, Brute Force)
- Real-time anomaly detection in network traffic
- Visualization of security events for analysts
- Threat scoring for prioritization

---

## ⚙️ Features

✔ AI-based attack detection (ML model)  
✔ SOC-style dashboard (Streamlit)  
✔ Threat classification (Normal / Probe / DoS / etc.)  
✔ Threat scoring system  
✔ Interactive sliders for simulation  
✔ SOC analytics (traffic + attack visualization)  
✔ Real-time simulation of network behavior  

---

## 🧠 How It Works

1. Network traffic data is simulated or loaded from dataset  
2. Data is preprocessed and cleaned  
3. ML model is trained using Scikit-learn  
4. Incoming data is analyzed for anomalies  
5. Model predicts type of attack  
6. Dashboard visualizes results and threat score  

---

## 🏗️ Architecture

Data (CICIDS / simulated logs)
↓
Preprocessing (Pandas, NumPy)
↓
Feature Engineering
↓
ML Model (Random Forest / Classification)
↓
Prediction Engine
↓
SOC Dashboard (Streamlit)
↓
Visualization & Alerts


---

## 🛠️ Tech Stack

- Python  
- Pandas  
- NumPy  
- Scikit-learn  
- Streamlit  
- Matplotlib / Seaborn  
- Joblib  

---

## 📊 Dataset Used
- CICIDS Dataset (or simulated network logs)
- Features include:
  - Packet size
  - Request rate
  - Failed logins
  - Traffic behavior patterns

---

## 📦 Installation

```bash
git clone https://github.com/vyawaha/ai-cyber-soc-system.git
cd ai-cyber-soc-system

pip install -r requirements.txt

## ▶️ How to Run
Train Model
python notebooks/src/train.py
Run Dashboard
streamlit run dashboard/app.py

## 📈 Sample Outputs
✔ Attack Detection Result
✔ SOC Dashboard Visualization
✔ Traffic Spike Graph
✔ Threat Score Meter

(Add screenshots in /images folder)

## 📸 Screenshots
Dashboard UI
Threat Detection Output
SOC Graphs
Prediction Results

## 🧠 Key Learnings
SOC workflow simulation
ML for cybersecurity
End-to-end system design
Data preprocessing for network logs
Model deployment using Streamlit

## 🔮 Future Improvements
Real-time log streaming (Kafka)
ELK stack integration
Geo-IP attack mapping
Docker deployment
Cloud deployment (AWS / Azure)

## 🙏 Acknowledgements
Special thanks to Umesh Yadav Sir for guidance, motivation, and helping me think beyond academic projects toward real-world systems.

## 👨‍💻 Author
AI/ML & Cybersecurity Enthusiast
Built for learning, internships, and real-world SOC simulation.

## 📌 Tags
#AI #MachineLearning #CyberSecurity #SOC #Streamlit #DataScience #Python



