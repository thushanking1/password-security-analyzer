# Password Security Analyzer

A beginner-friendly Python desktop application that analyzes password complexity and checks passwords against a small local blocklist. This project was developed as part of my cybersecurity learning journey to practice Python, modular programming, and defensive security concepts.

## Features

- Password length analysis
- Uppercase, lowercase, number, and special character detection
- Complexity score out of 5
- Password strength classification with dynamic text colors
- Common password detection using a local text file
- Show/hide password checkbox
- Clear button to reset the interface
- Offline analysis without intentionally saving or transmitting entered passwords

## Technologies Used

| Technology | Purpose |
| --- | --- |
| Python 3 | Application logic |
| Tkinter | Graphical user interface |
| pathlib | Local file path management |
| VS Code | Development environment |

## Project Structure

```text
Password-Security-Analyzer/
├── checker.py            # Password analysis functions
├── gui.py                # Tkinter graphical interface
├── common_passwords.txt  # Local sample password blocklist
└── README.md             # Project documentation
```

An optional `main.py` may contain the original terminal-based prototype.

## Installation and Usage

1. Install [Python 3](https://www.python.org/downloads/) with Tkinter support.
2. Download or clone this repository.
3. Open a terminal in the project folder.
4. Run the application:

   ```bash
   python gui.py
   ```

5. Enter a sample password and click **Analyze password**.
6. Review the results, or click **Clear** to reset the application.

No third-party Python packages are required. Keep `common_passwords.txt` in the same directory as `checker.py`.

## How It Works

The application awards one point for each of the following criteria:

| Requirement | Points |
| --- | ---: |
| At least 15 characters | 1 |
| Contains uppercase letters | 1 |
| Contains lowercase letters | 1 |
| Contains digits | 1 |
| Contains special characters (excluding whitespace) | 1 |
| **Maximum score** | **5** |

### Strength Classification

| Classification | Condition | Text color |
| --- | --- | --- |
| Weak | Fewer than 15 characters, score of 2 or less, or blocklist match | Red |
| Medium | Score of 3, at least 15 characters, no blocklist match | Orange |
| Strong | Score of 4, at least 15 characters, no blocklist match | Light green |
| Very Strong | Score of 5, at least 15 characters, no blocklist match | Green |

The application compares the entered password with a local list of sample common passwords using a case-insensitive check (the supplied blocklist entries should be lowercase). A match overrides the strength classification to Weak, even if the complexity score is high.

### Application Workflow

```mermaid
flowchart TD
    A[Enter sample password] --> B[Check password requirements]
    B --> C[Calculate complexity score]
    C --> D[Classify password strength]
    D --> E[Check local password blocklist]
    E --> F{Common password?}
    F -->|Yes| G[Set status to Weak]
    F -->|No| H[Keep calculated status]
    G --> I[Display results and color]
    H --> I
```

## Screenshots

<!-- Add your own application screenshot to screenshots/application.png, then uncomment the following line. -->
<!-- ![Password Security Analyzer](screenshots/application.png) -->

## Example Test Cases

These are suggested test cases for checking the current implementation, not a record of completed tests.

| Sample password | Expected score | Blocklist match | Expected status |
| --- | ---: | --- | --- |
| `password` | 1/5 | Yes | Weak |
| `Hello123` | 3/5 | No | Weak |
| `cybersecurity123` | 3/5 | No | Medium |
| `CyberSecurity123` | 4/5 | No | Strong |
| `Admin123456789!` | 5/5 | Yes | Weak |
| `River!Cloud7Moon` | 5/5 | No | Very Strong |

These examples assume the original sample blocklist and scoring rules are unchanged. Use fictional passwords for testing, never real account credentials.

## Security Limitations

- The score measures basic complexity, not actual resistance to password guessing.
- The local blocklist is small and is not a comprehensive breached-password database.
- Predictable patterns are not currently detected beyond the blocklist.
- A high score does not guarantee a secure password. Long, unique, unpredictable passwords and multi-factor authentication are important for account security.
- Clearing the interface is not a guarantee of secure erasure from computer memory.

## Skills Demonstrated

- Python functions, loops, conditions, and Boolean logic
- Modular programming and reusable backend functions
- Event-driven programming with Tkinter
- File handling and local blocklist validation
- Password security fundamentals
- GUI development and debugging

## Future Improvements

- Predictable password pattern detection
- Personalized security recommendations based on analysis results
- Improved error handling for missing blocklist files
- Automated unit tests
- More comprehensive offline blocklist

## Purpose

This is an educational defensive cybersecurity portfolio project, not a production-grade password auditing tool.
