# 🚀 HCL Hackathon: Full-Stack E-Commerce Platform

A modern, high-performance E-Commerce application built with a **FastAPI** backend and a **React (Vite)** frontend. This project features a robust user authentication system, category-based product browsing, and a sleek, responsive UI.



---

## 🛠️ Tech Stack

### Frontend
* **React.js (Vite)** - For a lightning-fast development experience.
* **Axios** - To handle seamless API communication.
* **CSS-in-JS** - Modern, clean styling with a focus on User Experience (UX).

### Backend
* **FastAPI** - High-performance Python framework for building APIs.
* **Pydantic** - Data validation and settings management using Python type annotations.
* **MongoDB (Motor)** - Asynchronous NoSQL database for flexible data storage.
* **Passlib/Bcrypt** - Industry-standard password hashing for security.

---

## ✨ Key Features

-   **Authentication:** Secure Sign-up and Login system with password encryption.
-   **Product Catalog:** Dynamic grid layout showcasing products with images, pricing, and ratings.
-   **Category Filtering:** Organised browsing via specific product categories.
-   **Responsive Design:** Optimized for both Desktop and Mobile viewing.
-   **Scalable Backend:** RESTful API design following Pydantic models for data integrity.

---

## 📁 Project Structure

```text
hackathonHCL/
├── backend/            # FastAPI Python Server
│   ├── main.py         # Entry point & API routes
│   ├── models.py       # Pydantic data schemas
│   ├── database.py     # MongoDB connection logic
│   └── venv/           # Python Virtual Environment
├── frontend/           # React + Vite Application
│   ├── src/
│   │   ├── assets/     # Images and local media
│   │   ├── App.jsx     # Main Logic & UI Components
│   │   └── index.css   # Global styles
│   └── package.json    # Frontend dependencies
└── README.md           # Project documentation
