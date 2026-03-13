# 🔐 Cryptography and Blockchain Fundamentals System

A **menu-driven console application** developed using **Python** that demonstrates core concepts of **Cryptography and Blockchain Fundamentals** such as SHA-256 hashing, Digital Signatures using public–private key cryptography, and a simple Vehicle Registration System.

This project is designed for academic learning and showcases how cryptographic techniques can be applied in real-world systems for **data integrity, authentication, and secure storage**.

---

## 🎯 Objective

The objective of this project is to:

* Implement **SHA-256 hashing** for secure message hashing
* Demonstrate **Digital Signature creation and verification**
* Build a **Vehicle Registration System** using structured data storage
* Create a **menu-driven console application** with input validation

---

## 🚀 Features

### 🔑 Cryptography Features

* Generate SHA-256 hash for any user message
* Generate **RSA Public–Private Key Pair**
* Sign messages using **Private Key**
* Verify signature using **Public Key**
* Detect **invalid or tampered signatures**

### 🚗 Vehicle Registration System

* Register vehicle using:

  * Number Plate (Unique ID)
  * Owner Name
  * Vehicle Model
* Retrieve vehicle details by Number Plate
* Prevent duplicate vehicle registration
* Display error message if vehicle not found

### 🧭 Application Features

* Fully **menu-driven loop system**
* Input validation and error handling
* Clean console output
* Simple data storage using Python dictionary

---

## 🧠 Cryptography Concepts Used

### 🔐 SHA-256 Hashing

* Converts input message into a **fixed-length encrypted hash**
* Used for **data integrity verification**
* Even a small change in message → completely different hash

### ✍️ Digital Signature (RSA Algorithm)

* Private Key → Used to sign the message
* Public Key → Used to verify the signature
* Provides:

  * Authentication
  * Message Integrity
  * Non-Repudiation

### 📦 Data Storage Concept

* Vehicle details stored using **Key-Value Structure (Dictionary)**
* Number Plate acts as a **unique identifier**

---

## 📂 Project Structure

```
cryptography-blockchain-system/
│
├── main.py
└── README.md
```

---

## ⚙️ Installation & Setup

### Step 1 — Install Python

Download Python from:
https://www.python.org/downloads/

### Step 2 — Install Required Library

```
pip install cryptography
```

### Step 3 — Clone Repository

```
git clone https://github.com/yourusername/cryptography-blockchain-system.git
```

### Step 4 — Run Program

```
cd cryptography-blockchain-system
python main.py
```

---

## 📋 Menu Options

1. Generate SHA-256 Hash
2. Generate Public-Private Keys
3. Sign Message
4. Verify Signature
5. Register Vehicle
6. Retrieve Vehicle
7. Exit

---

## 🔎 Input Validations Implemented

* Duplicate Vehicle Number Plate not allowed
* Signature verification without key generation not allowed
* Retrieval of unregistered vehicle handled with proper error message

---

## 🎓 Academic Purpose

This project is developed as part of an assignment to understand:

* Fundamentals of Cryptography
* Hashing Algorithms
* Digital Signatures
* Secure Data Storage Concepts
* Basic System Design

---

## 💡 Future Enhancements

* Store vehicle data in **JSON / Database**
* Add **Blockchain based vehicle history tracking**
* Convert application into **Flask / Django Web App**
* Implement **Proof of Work mining simulation**
* Build **GUI version using Tkinter / PyQt**
* Add **persistent key storage**

---

## 👩‍💻 Author

**Laxmi Bagade**
WordPress Developer | Python Learner | Blockchain Enthusiast

---

## ⭐ Support

If you found this project useful, consider giving it a ⭐ on GitHub.
