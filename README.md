# authorized-partner
# Authorized Partner – Signup Process Automation

Automated end-to-end (E2E) test suite for the user registration and onboarding flow on [Authorized Partner](https://authorized-partner.vercel.app/).

## 📋 Overview

This project automates functional and validation testing for the **Signup Process** of `authorized-partner.vercel.app`, ensuring new partner accounts can register reliably across valid and edge-case inputs.

### Automated Test Coverage
- **Happy Path Registration:** Valid partner details submission, form progression, and successful account creation confirmation.
- **Field & Format Validation:** Empty required fields, invalid email formats, weak passwords, and mismatched confirmation fields.
- **Duplicate Account Handling:** Verifying appropriate error feedback when registering with an already registered email/partner ID.
- **UI & Navigation Checks:** Form element visibility, step transitions, terms/conditions acceptance, and redirect verification.

---

## 🛠️ Tech Stack

- **Language:** Python 3.x
- **Automation Framework:** Playwright / Selenium *(update to match your framework)*
- **Test Runner:** Pytest
- **Target URL:** `https://authorized-partner.vercel.app/`

---

## 📂 Project Structure

```text
authorized-partner.vercel.app/
├── tests/
│   └── test_signup.py          # Signup test cases (positive & negative scenarios)
├── pages/
│   └── signup_page.py          # Page Object Model (POM) locators and actions
├── utils/
│   └── test_data.py            # Dynamic test user data generators
├── conftest.py                 # Browser & fixture setup
├── requirements.txt            # Python dependencies
└── README.md                   # Project documentation
```

---

## ⚙️ Prerequisites

- **Python 3.9+** installed
- **Git** installed
- Active internet connection to reach `https://authorized-partner.vercel.app/`

---

## 🚀 Setup & Installation

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/abinashmalla/authorized-partner.git](https://github.com/abinashmalla/authorized-partner.git)
   cd authorized-partner
   ```

2. **Create and activate a virtual environment:**
   ```bash
   # Windows (PowerShell)
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1

   # macOS / Linux
   python3 -m venv .venv
   source .venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
   *(If using Playwright, also run `playwright install`)*

4. **Configure environment variables (optional):**
   Create a `.env` file in the root directory if your tests use custom credentials or base URLs:
   ```env
   BASE_URL=[https://authorized-partner.vercel.app/](https://authorized-partner.vercel.app/)
   TEST_EMAIL=test.partner@example.com
   TEST_PASSWORD=YourSecurePassword123!
   ```

---

## ▶️ Running the Signup Tests

Run all signup automation tests:
```bash
pytest -v
```

Run a specific test file:
```bash
pytest tests/test_signup.py -v
```

Generate an HTML test report (if `pytest-html` is installed):
```bash
pytest --html=report.html --self-contained-html
```

---

## 🤝 Contributing

1. Create a feature branch (`git checkout -b feature/signup-edge-cases`).
2. Commit your changes (`git commit -m "Add OTP verification test case"`).
3. Push to the branch (`git push origin feature/signup-edge-cases`).
4. Open a Pull Request.
