# ⚽ Halisaha-Sniper: High-Precision Reservation Engine

[![Python Version](https://img.shields.io/badge/python-3.11%2B-blue.svg)](https://www.python.org/)
[![Playwright](https://img.shields.io/badge/framework-Playwright-green.svg)](https://playwright.dev/)
[![License](https://img.shields.io/badge/license-MIT-red.svg)](LICENSE)
[![Maintenance](https://img.shields.io/badge/Maintained%3F-yes-brightgreen.svg)](https://github.com/aligaffartoksoy/halisaha-sniper)


**Halisaha-Sniper** 
is a low-latency, high-precision automation engine designed for university sports facility reservation systems (specifically ASP.NET based). This project utilizes **Playwright** and **Busy-Wait** synchronization strategies to gain a millisecond advantage in high-traffic web booking environments.

---
## 🚀 Engineering Approach & Key Features
This project moves beyond standard automation by implementing the following technical competencies:
- **Sub-Millisecond Trigger Latency:** Utilizes the Python `datetime` module and microsecond-based loops to lock onto the target time with 0.001s precision.  
- **Intelligent DOM Polling:** Adaptive to server response time (TTFB), capturing the button the exact millisecond it drops into the DOM.  
- **Event-Driven Navigation:** Manages asynchronous triggers like `onchange="submit()"` using `expect_navigation` blocks to minimize page refresh overhead.  
- **Pre-emptive Execution:** Initiates the request milliseconds before the target time to compensate for network jitter and latency.  
- **Secure Secret Management:** Separates sensitive credentials from the codebase using a `.env` layer.  
---
## 🛠️ Architectural Flow
1. **Pre-authentication:** Login is performed minutes before the target time to ensure a fresh session.  
2. **Warm-up:** Navigates to the target URL beforehand to complete TCP/SSL handshakes.  
3. **Precision Sleep:** Enters a hybrid wait loop that minimizes CPU usage while maintaining millisecond alertness.  
4. **Target Acquisition:** Triggers the activity selection (e.g., "Halı Saha") to initiate the server post-back.  
5. **Execution:** Confirms the modal "Attached" to the DOM in milliseconds using a "Double-Tap" logic.  
---
## 📦 Installation & Setup
### 1️⃣ Requirements
```
python3 -m pip install -r requirements.txt
```
```
python3 -m playwright install chromium
```

2️⃣ Environment Variables

Create a .env file in the root directory and define your credentials:

USER_EMAIL=student_no@beun.edu.tr
USER_PASSWORD=your_password

3️⃣ Session Configuration

Update the HEDEF_OTURUM variable in sniper.py based on your desired slot:

```
* “13” → 21:00 - 22:00
* “14” → 22:00 - 23:00
```
⸻

🚦 Usage

python3 sniper.py

⸻

📊 Performance Logs (Example)

[08:30:00.000] 🚀 !!! ATTACK STARTED !!!
[08:30:00.011] 🏟️ Activity Selection Triggered
[08:30:01.079] 🖱️ 'Select' Button Captured (Latency: 1.06s)
[08:30:01.150] 🏆 RESERVATION SUCCESSFUL

⸻

📜 License & Disclaimer

This project is licensed under the MIT License. It is intended for educational and testing purposes only. The developer is not responsible for any account restrictions resulting from its use.

⸻

👨‍💻 Developer

Ali Gaffar Toksoy
Computer Engineering Student @ BEUN

⸻

⭐ If you find this project useful, consider giving it a star!