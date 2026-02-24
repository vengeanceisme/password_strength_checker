# 🔐 Password Strength Checker

A professional-grade password strength analyzer that evaluates passwords based on multiple security criteria. Designed for cybersecurity education and portfolio projects.

## Features

✅ **Comprehensive Analysis**
- Length validation (minimum 8 characters)
- Character diversity checks (uppercase, lowercase, digits, special characters)
- Pattern detection (sequential characters, repeating characters)
- Common password database matching
- Real-time feedback and recommendations

✅ **Security Scoring**
- 6-tier strength scale: Very Weak → Very Strong
- Visual strength indicator bar
- Detailed criteria breakdown

✅ **Pattern Recognition**
- Detects repeated characters (e.g., "aaaa")
- Identifies sequential patterns (e.g., "123" or "abcd")
- Flags dictionary words and common passwords

✅ **User-Friendly Interface**
- Interactive command-line tool
- Clear, actionable feedback
- Emoji indicators for quick visual feedback

## Installation

```bash
# Clone the repository
git clone https://github.com/yourusername/password_strength_checker.git
cd password_strength_checker

# No external dependencies required!
# Uses only Python standard library
```

## Usage

### Interactive Mode

```bash
python3 password_checker.py
```

Then enter passwords one at a time to check their strength:

```
🔐 PASSWORD STRENGTH CHECKER
============================================================
Enter a password to check (or 'quit' to exit): MySecurePass123!
------------------------------------------------------------
Password Length: 17 characters
Strength: Very Strong [█████░]

Criteria Check:
  • Length (8+ chars): ✅
  • Uppercase: ✅
  • Lowercase: ✅
  • Digits: ✅
  • Special Characters: ✅

Feedback:
  ✅ Strong password!
------------------------------------------------------------
```

### Using as a Module

```python
from password_checker import PasswordStrengthChecker

checker = PasswordStrengthChecker()
result = checker.analyze_password("MyPassword123!")

print(f"Strength: {result['strength_level']}")
print(f"Score: {result['score']}/5")
print(f"Feedback: {result['feedback']}")
```

## Strength Levels

| Level | Score | Requirements |
|-------|-------|--------------|
| Very Weak | 0 | Does not meet basic criteria |
| Weak | 1 | Missing multiple character types |
| Fair | 2 | Basic criteria met |
| Good | 3 | Most criteria met |
| Strong | 4 | All criteria met, good length |
| Very Strong | 5 | Excellent length and diversity |

## Security Criteria

1. **Length**: Minimum 8 characters
   - 8-11 chars: 1 point
   - 12-15 chars: 2 points
   - 16+ chars: 3 points

2. **Uppercase Letters**: A-Z (1 point)

3. **Lowercase Letters**: a-z (1 point)

4. **Digits**: 0-9 (1 point)

5. **Special Characters**: !@#$%^&* etc. (1 point)

6. **Pattern Detection**: Penalizes sequential/repeating characters

7. **Common Password Check**: Flags known weak passwords

## Running Tests

```bash
python3 -m unittest test_password_checker.py -v
```

Test coverage includes:
- Weak password detection
- Common password identification
- Pattern recognition
- Character type detection
- Length scoring
- Feedback generation

## Project Structure

```
password_strength_checker/
├── password_checker.py          # Main module with PasswordStrengthChecker class
├── test_password_checker.py     # Unit tests
└── README.md                    # This file
```

## Example Weak Passwords (Don't Use!)

- `password123` - Common password
- `12341234` - Repeating pattern
- `abcdef` - Too short and sequential
- `qwerty` - Keyboard pattern
- `aaaaaa` - Repeating characters

## Example Strong Passwords

- `MySecurePass123!` - Mix of all character types
- `BlueSky$2024!Cyber` - Long, diverse, no patterns
- `Tr0pic@lSunset#92` - Good length with special chars

## How It Works

The `PasswordStrengthChecker` class:

1. **Analyzes** passwords against multiple criteria
2. **Detects** weak patterns and common passwords
3. **Scores** based on met criteria (0-5 scale)
4. **Provides** actionable feedback for improvement

## Use Cases

- **Security Training**: Teach password best practices
- **Account Registration**: Validate user passwords
- **Security Audits**: Analyze password strength across systems
- **Educational Projects**: Learn cybersecurity concepts

## Limitations

- Does not check against massive password dictionaries
- Does not validate against data breach databases (like Have I Been Pwned?)
- Pattern detection is pattern-based, not ML-based

## Future Enhancements

- [ ] Integration with Have I Been Pwned? API
- [ ] Cracking time estimation
- [ ] Entropy calculation
- [ ] Batch password file analysis
- [ ] Custom password rule engine
- [ ] Keyboard pattern detection refinements

## Security Disclaimer

This tool is for **educational purposes** to demonstrate password strength concepts. Use proper cryptographic libraries and security best practices in production environments.

## License

MIT License - See LICENSE file for details

## Contributing

Contributions welcome! Please feel free to submit pull requests or issues.

## Author

Created as a cybersecurity portfolio project demonstrating:
- Python OOP principles
- Security best practices
- Unit testing
- User-friendly CLI design

---

**Stay Secure! 🔐**
