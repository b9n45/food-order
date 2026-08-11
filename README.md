# GourmetBite Food Ordering Website

A full-stack food ordering application built with a Python backend, SQLite database, and Streamlit frontend featuring a clean white theme interface.

![Application Screenshot](image.png)

## Overview

- Built with Python and Streamlit for interactive user interface rendering.
- Features a clean light mode white design aesthetic with consistent color tokens and typography.
- Uses SQLite for persistent storage of food items, categories, customer orders, and discount coupons.
- Integrates high-resolution food images sourced directly from Unsplash.

## Core Features

- Food catalog categorized into Pizzas, Burgers, Sushi, Pastas, Desserts, and Beverages.
- Dish filtering by category, vegetarian diet preference, and chef recommendations.
- Keyword search and sorting options by popularity, rating, and price.
- Dynamic shopping cart with quantity modifications and order total calculation.
- Coupon discount engine supporting promo code validation.
- Checkout system with customer delivery details and multiple payment options.
- Order tracker providing step-by-step order status progress.
- Order history log for reviewing previous transactions.
- Admin portal for updating order statuses, viewing sales analytics, and adding menu items.

## Project Structure

- app.py: Main Streamlit frontend interface and layout logic.
- backend.py: Business logic, database query handlers, cart math, and order services.
- database.py: SQLite schema setup and menu seed data generator.
- image.png: Project banner visual asset.

## Getting Started

- Install Python version 3.10 or higher.
- Install required Python packages: streamlit, pandas, pillow, requests.
- Run database initialization: python database.py
- Launch application: streamlit run app.py
- Open browser at http://localhost:8501
