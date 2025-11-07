# 🧠 IBPS Job Scraper & Django REST API (Demo Task - Pinak Venture)

This repository contains two parts:

1. **IBPS Job Scraper** — A Python script that scrapes job/recruitment notifications from the [IBPS Career Page](https://www.ibps.in/career/) and saves the results into a CSV file.
2. **Django REST API** — A small Django project using **Django REST Framework (DRF)** and **JWT Authentication**, which includes an API endpoint for login.

---

## 📂 Project Structure

```
ibps_job_scraper/
│
├── scraper/
│   ├── scraper.py                # Web scraping script
│   ├── ibps_jobs.csv             # Output CSV file
│   ├── requirements.txt          # Scraper dependencies
│
├── django_api/
│   ├── manage.py                 # Django management script
│   ├── jobapi/                   # Django project folder
│   │   ├── settings.py
│   │   ├── urls.py
│   │   ├── wsgi.py
│   │   ├── asgi.py
│   │
│   ├── account/                  # App for authentication
│   │   ├── views.py
│   │   ├── urls.py
│   │   ├── models.py
│   │   ├── serializers.py
│   │
│   ├── requirements.txt          # Django API dependencies
│
└── README.md                     # Project documentation
```

---

## 🧩 PART 1 — IBPS Web Scraper

### 📜 Description

This script scrapes IBPS job notifications and extracts:

* **Job Title**
* **Location**
* **Post/Publish Date**
* **Link to details page**

It saves all the extracted jobs into a CSV file using **Pandas**.

### 🚀 Run Instructions

```bash
cd scraper
pip install -r requirements.txt
python scraper.py
```

After running, check:

```
ibps_jobs.csv
```

It contains the scraped job listings.

### ⚙️ Requirements (`scraper/requirements.txt`)

```
requests>=2.31.0
beautifulsoup4>=4.12.2
pandas>=2.1.0
certifi>=2025.1.31
urllib3>=2.0.7
```

---

## 🧩 PART 2 — Django REST API (JWT Authentication)

### 📜 Description

This Django REST API provides:

* **POST /api/login/** → Authenticates user and returns JWT token
* Uses `djangorestframework` and `djangorestframework-simplejwt`

### 🚀 Run Instructions

```bash
cd django_api
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser --username testuser --email test@example.com
python manage.py runserver
```

### 🧠 API Endpoints

| Method | Endpoint      | Description                                    |
| ------ | ------------- | ---------------------------------------------- |
| POST   | `/api/login/` | Accepts username & password, returns JWT token |

**Example request (Postman / cURL):**

```json
POST http://127.0.0.1:8000/api/login/
{
  "username": "testuser",
  "password": "yourpassword"
}
```

**Response:**

```json
{
  "access": "<JWT_ACCESS_TOKEN>",
  "refresh": "<JWT_REFRESH_TOKEN>"
}
```

---

## 🧰 Requirements (`django_api/requirements.txt`)

```
Django>=5.0
djangorestframework>=3.15
djangorestframework-simplejwt>=5.3.1
PyJWT>=2.8.0
```

---



