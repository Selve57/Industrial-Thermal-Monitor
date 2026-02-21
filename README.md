# Thermal Monitoring & Logging System (T.M.L.S.)

**Version: 0.01 (Initial Prototype)**

A robust Python-based industrial simulation tool for real-time temperature monitoring and automated data logging.

---

## 👋 About this Project
**This is my very first programming project!** I am currently learning Python and building this tool to understand industrial logic, data synchronization, and logging. 

**Feedback is highly appreciated!** If you have any suggestions on how to improve the code, the logic, or the documentation, please feel free to let me know. I'm eager to learn!

---

## 🚀 Features
- **Time Synchronization:** Automatically synchronizes with the next 10-second mark of the system clock.
- **Visual HMI:** Color-coded terminal output (ANSI) for immediate status recognition.
- **Industrial Symbols:** Uses high-visibility block symbols (▲, ▼, █).
- **Automated Logging:** Saves all events to a persistent `.txt` log file with UTF-8 encoding.

## 🛠️ Technical Specifications
- **Logic:** Threshold-based monitoring (Min/Max settings).
- **Language:** Python 3.x
- **Libraries:** `random`, `time`, `datetime`

## 📊 Status Indicators
| Status | Symbol | Description | Terminal Color |
| :--- | :---: | :--- | :--- |
| **HIGH** | ▲ | Temperature exceeds maximum threshold | Red |
| **MID** | █ | Temperature within normal range | Green |
| **LOW** | ▼ | Temperature below minimum threshold | Blue |

## 📖 How to Use
1. Configure your thresholds in the `Max_Temp` and `Min_Temp` variables.
2. Run the script: `en.thermal_monitor`.
3. Wait for the automatic 10-second synchronization.
4. Monitor the live feed in your terminal and check the `machine_Log2.txt` for historical data.

---
*Learning by doing. Developed with a focus on industrial process simulation.*