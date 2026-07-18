# Student Management System API

A simple REST API built using Flask and SQLite that performs CRUD (Create, Read, Update, Delete) operations on student records.

## Features

- Add a student
- View all students
- View a single student
- Update student details
- Delete a student
- SQLite database integration
- RESTful API
- Tested using Postman

## Technologies Used

- Python
- Flask
- SQLite
- Postman
- Git
- GitHub

## Project Structure

```
BE-01/
│── app.py
│── database.py
│── students.db
│── requirements.txt
│── README.md
│── .gitignore
```

## Installation

### Clone the repository

```bash
git clone <repository-url>
```

### Move into the project

```bash
cd BE-01
```

### Create a virtual environment

```bash
python -m venv venv
```

### Activate the virtual environment

Windows:

```bash
venv\Scripts\activate
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Run the application

```bash
python app.py
```

The server will start at:

```
http://127.0.0.1:5000
```

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | /students | Get all students |
| GET | /students/<id> | Get one student |
| POST | /students | Add a student |
| PUT | /students/<id> | Update a student |
| DELETE | /students/<id> | Delete a student |

## Author

**Vamshi Krishna**

CMR Engineering College

CSE (AI & ML)