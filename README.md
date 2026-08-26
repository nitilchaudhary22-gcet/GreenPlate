# GreenPlate 🌱

> A food donation management platform designed to help reduce food waste by connecting food donors with NGOs through a structured digital workflow.

GreenPlate provides a role-based platform where restaurants can list surplus food donations and NGOs can discover, claim, and track those donations through pickup.

The project focuses on turning surplus food into actionable donation opportunities through a simple and structured workflow.

---

## ✨ Features

### 🏪 Restaurant Portal

- Secure registration and login
- Restaurant dashboard
- Create food donation listings
- Specify food quantity, type, description, and expiry time
- View previous donations
- Edit donation details
- Delete donations
- Track donation status

### 🤝 NGO Portal

- Secure NGO registration and login
- NGO dashboard
- Browse available food donations
- Search donations by food or restaurant
- Filter donations by food type
- View donation details
- Claim available donations
- Track claimed donations
- Mark donations as picked up

### 🔐 Authentication & Access Control

- Role-based authentication
- Password hashing using Werkzeug
- Session-based login protection
- Separate access for Restaurant, NGO, and Admin roles
- Ownership validation for donation operations

### 📦 Donation Lifecycle

```text
Available
    ↓
Claimed
    ↓
Picked Up
