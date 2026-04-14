# 🛡️ AI-Powered Cybersecurity SOC Dashboard

![Python](https://img.shields.io/badge/Python-3.10-blue)
![Machine Learning](https://img.shields.io/badge/Machine%20Learning-RandomForest-green)
![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-red)
![Status](https://img.shields.io/badge/Project-Completed-brightgreen)

---

## 🚀 Overview
An AI-powered Security Operations Center (SOC) simulation system that detects cyber threats using Machine Learning and visualizes security events through an interactive dashboard.

This project simulates real-world SOC environments used in cybersecurity companies for threat monitoring, anomaly detection, and incident analysis.

---

## 🎯 Problem Statement
Traditional rule-based security systems fail to detect modern cyber attacks.

This system solves:
- Cyber attack detection (DoS, Probe, Brute Force)
- Real-time anomaly detection in network traffic
- Security event visualization
- Threat prioritization using scoring

---

## ⚙️ Features

✔ AI-based attack classification  
✔ SOC-style interactive dashboard  
✔ Threat scoring system  
✔ Real-time simulation of network traffic  
✔ Attack type prediction (Normal / DoS / Probe / etc.)  
✔ Security analytics & visualization  

---

## 🧠 How It Works

Network Data → Preprocessing → Feature Engineering → ML Model → Prediction Engine → SOC Dashboard → Visualization

---

## 🏗️ Architecture

Network Traffic Data (CICIDS / Simulated Logs)
↓
Data Preprocessing (Pandas, NumPy)
↓
Feature Engineering
↓
ML Model (Random Forest Classifier)
↓
Prediction Engine
↓
Streamlit SOC Dashboard
↓
Visualization & Alerts

---

## 🛠️ Tech Stack

- Python 🐍  
- Pandas  
- NumPy  
- Scikit-learn  
- Streamlit  
- Matplotlib / Seaborn  
- Joblib  

---

## 📊 Dataset
- CICIDS Dataset (or simulated network traffic logs)

Features include:
- Packet size
- Request rate
- Failed login attempts
- Traffic behavior patterns

---

## 📦 Installation

```bash
git clone https://github.com/your-username/ai-cyber-soc-system.git
cd ai-cyber-soc-system

pip install -r requirements.txt


---

▶️ How to Run
1️⃣ Train Model
python notebooks/src/train.py
2️⃣ Run Dashboard
streamlit run dashboard/app.py

---

📈 ## Results
✔ Attack detection output
✔ SOC dashboard visualization
✔ Traffic anomaly graphs
✔ Threat scoring meter

(Add screenshots in /images folder)

---

🧠 ## Key Learnings
SOC workflow simulation
Machine Learning for cybersecurity
End-to-end system design
Data preprocessing for network logs
Model deployment using Streamlit

---

🔮 ## Future Improvements
Real-time log streaming (Kafka)
ELK Stack integration
Geo-IP attack tracking
Docker deployment
Cloud deployment (AWS / Azure)

---

🙏 ## Acknowledgements
Special thanks to Umesh Yadav Sir for guidance, motivation, and helping me think beyond academic projects toward real-world systems

---

👨‍💻 Author
Muktai Vyawahare
AI/ML & Cybersecurity Enthusiast
Built for internships, learning, and SOC simulation

---

📌 Tags
#AI #MachineLearning #CyberSecurity #SOC #Streamlit #Python #DataScience
