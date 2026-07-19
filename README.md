# Fully Functional E-Commerce Backend API

A robust and scalable backend for an e-commerce platform built with Python and Django. This project handles the core business logic for digital storefronts, including secure user authentication, product management, and a complete checkout pipeline. 

A key feature of this architecture is the integration of the **SSLCOMMERZ** payment gateway, allowing for secure, real-time transaction processing.

## 🚀 Tech Stack
* **Framework:** Django, Python
* **Database:** MySQL (via `mysqlclient`)
* **Payment Gateway:** SSLCOMMERZ API
* **Environment Management:** `python-dotenv`
* **Image Processing:** Pillow

## ⚙️ Core Features
* **Payment Integration:** Secure checkout workflow integrating SSLCOMMERZ for sandbox/live payment validation.
* **Database Architecture:** Relational data models for Products, Categories, Users, and Orders using MySQL.
* **Environment Security:** Sensitive credentials and API keys are isolated using environment variables.
* **Media Handling:** Automated processing and routing for product images and static assets.
