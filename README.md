# 🏦 Python Banking System

A console-based banking system built with **Python and Object-Oriented Programming (OOP)**.

This project was created as a practical Python project to apply classes, objects, methods, dictionaries, CRUD operations, validation, and basic transaction handling in a real-world-style application.

## ✨ Features

- Create bank accounts
- Generate a random 8-digit account number
- Set an initial account balance
- Deposit money
- Withdraw money
- Check account balance
- Transfer money between accounts
- View transaction history
- List all accounts
- Update an account owner's name
- Delete an account
- Interactive terminal menu

## 🧱 Project Structure

```text
banking-system/
├── banking_system.py
├── README.md
├── .gitignore
└── LICENSE
```

## 🧠 OOP Concepts Used

### `Account`

Represents an individual bank account.

It stores:

- Owner name
- Account number
- Balance
- Transaction history

It provides methods for:

- Depositing money
- Withdrawing money
- Checking balance
- Viewing transaction history

### `BankSystem`

Represents the banking system that manages multiple accounts.

It handles:

- Account creation
- Account lookup
- Account listing
- Owner-name updates
- Account deletion
- Transfers between accounts

Accounts are stored in a Python dictionary using the account number as the key.

## ⚙️ Requirements

- Python 3.x
- No external Python packages are required.

## 🚀 How to Run

Clone the repository:

```bash
git clone YOUR_REPOSITORY_URL
cd banking-system
```

Run the program:

```bash
python banking_system.py
```

On some systems, you may need:

```bash
python3 banking_system.py
```

## 🖥️ Example Menu

```text
===== BANKING SYSTEM MENU =====
1. Create account
2. Deposit
3. Withdraw
4. Check balance
5. Transfer
6. View transaction history
7. List all accounts
8. Update account owner name
9. Delete account
0. Quit
```

## 🔄 Basic Workflow

```text
Start
  ↓
Create BankSystem
  ↓
Display Menu
  ↓
Choose Operation
  ├── Create Account
  ├── Deposit
  ├── Withdraw
  ├── Check Balance
  ├── Transfer
  ├── View History
  ├── List Accounts
  ├── Update Owner
  └── Delete Account
  ↓
Return to Menu
  ↓
Quit
```

## ⚠️ Project Scope

This is an **educational project**, not a production banking application.

It does not currently include:

- A database
- User authentication
- Password/PIN security
- Persistent data storage
- Encryption
- A graphical or web interface
- Real banking/payment integrations
- Production-grade financial validation

The purpose is to practice Python programming and OOP through a realistic project.

## 🛠️ Future Improvements

Possible improvements for future versions:

- Add persistent storage with SQLite
- Add customer authentication
- Add PIN/password protection
- Improve transaction records with timestamps
- Add transaction IDs
- Add account types
- Add better input/error handling
- Separate the project into multiple modules
- Add automated tests with `pytest`
- Add logging
- Build a GUI or web interface
- Use `decimal.Decimal` for safer monetary calculations

## 📚 What I Learned

This project helped practice:

- Classes and objects
- Constructors (`__init__`)
- Instance attributes
- Instance methods
- Encapsulation
- Object relationships
- Dictionaries
- CRUD operations
- Input handling
- Conditional logic
- Loops
- Error validation
- Basic transaction logic

## 👤 Author

**Mr Nobody**

GitHub: [@mrogamms-oss](https://github.com/mrogamms-oss)

---

⭐ This project is part of my journey from learning Python to building practical software.
