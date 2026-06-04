# Online Feedback Collector with Admin Dashboard

## Project Overview

The Online Feedback Collector is a full-stack web application developed using Flask, SQLite, HTML, CSS, JavaScript, Bootstrap, and Chart.js.

The application allows users to submit feedback through a web form. All feedback is stored in an SQLite database and can be viewed by an administrator through a secure dashboard. The dashboard provides statistics, feedback records, and data export functionality.

---

## Features

### User Features

* Submit feedback through an online form
* Enter name, email, rating, and comments
* Simple and responsive user interface

### Admin Features

* Secure admin login
* View all submitted feedback
* Display total feedback count
* Calculate average rating
* Export feedback data as CSV
* REST API endpoint for feedback data

---

## Technologies Used

### Frontend

* HTML5
* CSS3
* JavaScript
* Bootstrap 5

### Backend

* Python
* Flask

### Database

* SQLite

### Data Visualization

* Chart.js

---

## Project Structure

OnlineFeedbackCollector/

├── app.py

├── requirements.txt

├── database.db

├── static/

│   ├── css/

│   │   └── style.css

│   └── js/

│       └── script.js

├── templates/

│   ├── layout.html

│   ├── index.html

│   ├── admin.html

│   └── login.html

└── README.md

---

## Installation

### Step 1: Clone or Download Project

Download the project folder and open it in VS Code.

### Step 2: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 3: Run the Application

```bash
python app.py
```

### Step 4: Open Browser

Visit:

```text
http://127.0.0.1:5000
```

---

## Default Admin Credentials

Username: admin

Password: admin123

---

## Database Schema

Table: Feedback

| Field          | Type      |
| -------------- | --------- |
| id             | Integer   |
| name           | Text      |
| email          | Text      |
| rating         | Integer   |
| comments       | Text      |
| date_submitted | Timestamp |

---

## API Endpoint

### Get All Feedback

```text
/api/feedback
```

Returns all feedback data in JSON format.

---

## Learning Outcomes

* Frontend and Backend Integration
* Flask Routing
* Form Handling
* Database Operations
* Authentication
* Data Visualization
* REST API Development
* CSV Export Functionality

---

## Future Enhancements

* Email Notifications
* Advanced Analytics Dashboard
* User Authentication
* Search and Filter Feedback
* Cloud Deployment

---

## Author

Developed as a Full-Stack Web Development Project using Flask and SQLite.
