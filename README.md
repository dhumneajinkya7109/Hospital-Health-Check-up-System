# 🏥 Hospital Health Check-Up System

A menu-driven Python console application for registering patients, calculating BMI, flagging emergencies and saving check-up reports. Built as a beginner project to practise core Python concepts.

## ✨ Features

- **Add patients** with name, birth year, gender, weight, height, temperature and pulse
- **View patients** with age, BMI and BMI category
- **Assign doctors** by department
- **Generate reports** with temperature status, emergency level and fee, saved to `patient_reports.txt`
- **Set medicine reminders**, displayed as a list during the session
- **View a room check schedule** and a variable scope demo

## 🛠️ Tech Stack

- Python 3.6 or later
- Built-in `datetime` module
- [`colorama`](https://pypi.org/project/colorama/) (optional, for coloured output)

## 🚀 Getting Started

```bash
git clone https://github.com/dhumneajinkya7109/Hospital-Health-Check-up-System.git
cd Hospital-Health-Check-up-System
pip install colorama   # optional
python ajinkya_dhumne_hospital_health_check-up_project.py
```

## 📋 Menu

```text
1. Add Patient
2. Show Patients
3. Assign Doctor
4. Generate Report
5. Show Nested Loop Schedule
6. Show Scope Demo
7. Medicine Reminder
8. Exit
```

## 📐 Rules Used

These are simplified rules for learning, not medical guidance.

| BMI | Category |
|-----|----------|
| Below 18.5 | Underweight |
| 18.5 to below 25 | Normal |
| 25 to below 30 | Overweight |
| 30 and above | Obese |

| Condition | Emergency Level |
|-----------|-----------------|
| Temperature ≥ 103 °F and pulse > 120 | High Emergency |
| Temperature ≥ 103 °F or pulse > 120 | Medium Emergency |
| Otherwise | Normal |

| Temperature | Status |
|-------------|--------|
| Above 100 °F | Fever |
| Below 95 °F | Low Temperature |
| 95 to 100 °F | Normal Temperature |

**Fee:** Rs. 500, less a 10% discount (Rs. 450).

## 👨‍⚕️ Departments and Doctors

| Department | Doctor |
|------------|--------|
| General | Dr. Mehta |
| Cardiology | Dr. Sharma |
| Orthopedic | Dr. Khan |
| Dermatology | No doctor available yet |

## 🧠 Python Concepts Covered

- Variables, data types, operators and type casting
- Strings, lists, tuples, sets and dictionaries
- Conditionals, `for`, `while` and nested loops
- Functions, lambda and variable scope
- Classes, inheritance and polymorphism
- Exception handling and file handling

## 🔮 Future Improvements

- Validate inputs such as height, weight and patient number
- Store patient records in a database
- Add a graphical or web interface
- <img width="320" height="435" alt="image" src="https://github.com/user-attachments/assets/96deb72a-9a72-40cc-a5e5-ecadab8f3762" />


## 👤 Author

**Ajinkya Dhumne**
[GitHub](https://github.com/dhumneajinkya7109) · [LinkedIn](https://linkedin.com/in/ajinkyadhumne)

## 📄 License

This project is licensed under the [MIT License](LICENSE).
