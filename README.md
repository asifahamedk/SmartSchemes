# Smart Beneficiary Scheme Mapping and Grievance Redressal System using Machine Learning

## 📌 Project Overview

The **Smart Beneficiary Scheme Mapping and Grievance Redressal System** is a Django-based web application designed to streamline the management of government welfare schemes and citizen grievances. The system leverages Machine Learning to intelligently recommend suitable schemes for beneficiaries based on their demographic and socio-economic details.

This project aims to improve transparency, efficiency, and accessibility in welfare administration by automating beneficiary eligibility mapping and providing a centralized grievance management platform.

---

## 🚀 Features

### Beneficiary Management

* Add, update, view, and delete beneficiary records.
* Store beneficiary details such as age, gender, income, occupation, disability status, and other eligibility criteria.
* Display total beneficiary count through an interactive dashboard.

### Scheme Management

* Manage government welfare schemes.
* Perform CRUD operations on schemes.
* Maintain scheme eligibility information and descriptions.

### Machine Learning-Based Scheme Recommendation

* Predict the most suitable welfare scheme for a beneficiary.
* Trained using beneficiary demographic data.
* Integrated directly into the Django application.
* Uses pre-trained ML models for real-time predictions.

### Grievance Redressal System

* Register grievances submitted by beneficiaries.
* Track and manage grievance records.
* Update grievance status efficiently.

### User-Friendly Interface

* Responsive templates using Django templating.
* Easy navigation between modules.
* Dashboard for quick insights.

---

## 🛠️ Technologies Used

### Backend

* Python
* Django

### Frontend

* HTML
* CSS
* Bootstrap

### Database

* SQLite

### Machine Learning

* Scikit-learn
* Pandas
* NumPy
* Pickle

### Version Control

* Git
* GitHub

---

## 🧠 Machine Learning Workflow

1. Collect beneficiary data.
2. Preprocess and encode categorical variables.
3. Train the machine learning model using historical data.
4. Save the trained model and encoders using Pickle.
5. Integrate the model into Django.
6. Predict eligible schemes for new beneficiaries in real time.

---

## 📂 Project Structure

```
SmartSchemes/
│
├── SmartSchemes/
├── beneficiaries/
├── grievances/
├── schemes/
├── ml_models/
├── templates/
├── manage.py
├── db.sqlite3
└── .gitignore
```

---

## ⚙️ Installation and Setup

### Clone the Repository

```bash
git clone https://github.com/asifahamedk/SmartSchemes.git
cd SmartSchemes
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Virtual Environment

#### Windows

```bash
venv\Scripts\activate
```

#### macOS/Linux

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Apply Migrations

```bash
python manage.py migrate
```

### Run the Development Server

```bash
python manage.py runserver
```

### Access the Application

Open your browser and visit:

```
http://127.0.0.1:8000/
```

---

## 📊 Future Enhancements

* User authentication and role-based access control.
* Email and SMS notifications for grievance updates.
* Advanced ML models for improved prediction accuracy.
* Deployment on cloud platforms.
* Analytics dashboard for government administrators.
* Integration with real government databases and APIs.

---

## 💡 Key Learning Outcomes

* Building full-stack applications using Django.
* Integrating Machine Learning models into web applications.
* Managing multiple Django apps within a single project.
* Implementing CRUD functionality.
* Handling Git and GitHub workflows.
* Applying ML concepts to solve real-world problems.

---

## 👨‍💻 Author

**Asif Ahamed K**

* LinkedIn: https://www.linkedin.com/in/asif-ahamed-k
* GitHub: https://github.com/asifahamedk
* Email: [asifahamedk786@gmail.com](mailto:asifahamedk786@gmail.com)

---

## ⭐ If you found this project useful, consider giving it a star on GitHub!
