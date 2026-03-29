Parabank-QA

Description

Parabank-QA is an automated testing project built using Playwright with Python.
It tests core user functionalities of the Parabank demo banking application, including user registration, login, and account creation.

The tests run against the following application:
https://parabank.parasoft.com/parabank/index.htm

Features
Automated user registration
Automated login testing
New bank account creation
Random generation of:
Username
Password
Customer name
End-to-end test flow simulation


Tech Stack
Python
Playwright (Python)

Installation

Clone the repository:

git clone https://github.com/yourusername/parabank-qa.git
cd parabank-qa

Install dependencies:

pip install -r requirements.txt

Install Playwright browsers:

playwright install

Usage

Run the tests using this command through VS Code terminal:

pytest tests/


Test Scenarios

The project currently covers:

User Registration
Generates random user details
Registers a new customer
Login
Logs in using newly created credentials
Account Creation
Creates a new bank account after login

Test Data

To avoid duplication and ensure repeatability, the project generates random:

Usernames
Passwords
Customer names

This ensures each test run is independent.