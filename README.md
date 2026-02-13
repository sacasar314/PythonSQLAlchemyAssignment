# SQLite & SQLAlchemy Project

This project demonstrates how to use SQLAlchemy with SQLite in Python to:
- Define database models
- Create relationships
- Perform CRUD operations
- Use aggregations
- Apply cascading deletes
- Execute filtered and grouped queries

## Project Structure
- `shop.py` — Main script using SQLAlchemy and SQLite
- `venv/` — Virtual environment (do not edit)
- `README.md` — This file

## Models
- `User` — Describes information about users, including name and email
- `Product` — Provides information about the different products available
- `Order` — Lists the orders placed per user

## Relationships
- A `User` can have many `Orders`
- A `Product` can appear in many `Orders`
- Relationships are defined using `relationship()` with `back_populates`
