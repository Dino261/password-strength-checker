# Password Strength Checker

A beginner-friendly Python script that scores a password and labels it
**Weak**, **Medium**, or **Strong**.

## How it works

The script adds 1 point for each rule the password satisfies:

| Rule | Points |
|---|---|
| At least 8 characters long | 1 |
| Contains an uppercase letter (A–Z) | 1 |
| Contains a lowercase letter (a–z) | 1 |
| Contains a number (0–9) | 1 |
| Contains a symbol (`!@#$%^&*`) | 1 |

Total score out of 5:

- **0–2 points → Weak**
- **3–4 points → Medium**
- **5 points → Strong**

## How to run

```bash
python password_strength_checker.py
