import re
import string
from typing import Tuple, List


class PasswordStrengthChecker:
    """
    A comprehensive password strength analyzer that evaluates passwords
    based on multiple security criteria.
    """
    
    def __init__(self):
        self.min_length = 8
        self.strength_levels = {
            0: "Very Weak",
            1: "Weak",
            2: "Fair",
            3: "Good",
            4: "Strong",
            5: "Very Strong"
        }
    
    def check_length(self, password: str) -> int:
        """Check password length and return points."""
        if len(password) < self.min_length:
            return 0
        elif len(password) < 12:
            return 1
        elif len(password) < 16:
            return 2
        else:
            return 3
    
    def check_uppercase(self, password: str) -> int:
        """Check for uppercase letters."""
        return 1 if any(c.isupper() for c in password) else 0
    
    def check_lowercase(self, password: str) -> int:
        """Check for lowercase letters."""
        return 1 if any(c.islower() for c in password) else 0
    
    def check_digits(self, password: str) -> int:
        """Check for digits."""
        return 1 if any(c.isdigit() for c in password) else 0
    
    def check_special_chars(self, password: str) -> int:
        """Check for special characters."""
        special_chars = set(string.punctuation)
        return 1 if any(c in special_chars for c in password) else 0
    
    def check_common_patterns(self, password: str) -> bool:
        """Check for common weak patterns."""
        weak_patterns = [
            r'(.)\1{2,}',  # Repeating characters
            r'^\d+$',      # Only digits
            r'^[a-z]+$',   # Only lowercase
            r'^[A-Z]+$',   # Only uppercase
            r'123|234|345|456|567|678|789|890',  # Sequential numbers
            r'abc|bcd|cde|def|efg|fgh|ghi|hij|ijk|jkl|klm|lmn|mno|nop|opq|pqr|qrs|rst|stu|tuv|uvw|vwx|wxy|xyz',  # Sequential letters
        ]
        
        for pattern in weak_patterns:
            if re.search(pattern, password, re.IGNORECASE):
                return True
        return False
    
    def check_common_passwords(self, password: str) -> bool:
        """Check against list of commonly used passwords."""
        common_passwords = [
            "password", "123456", "password123", "admin", "letmein",
            "qwerty", "master", "monkey", "dragon", "baseball",
            "iloveyou", "aaaaaa", "password1", "123123", "welcome"
        ]
        return password.lower() in common_passwords
    
    def analyze_password(self, password: str) -> dict:
        """
        Comprehensive password analysis.
        
        Returns:
            dict: Analysis results including strength score, level, and feedback
        """
        analysis = {
            "password_length": len(password),
            "checks": {
                "length": self.check_length(password),
                "uppercase": self.check_uppercase(password),
                "lowercase": self.check_lowercase(password),
                "digits": self.check_digits(password),
                "special_chars": self.check_special_chars(password),
            },
            "weak_patterns_detected": self.check_common_patterns(password),
            "is_common_password": self.check_common_passwords(password),
            "feedback": []
        }
        
        # Calculate strength score
        score = sum(analysis["checks"].values())
        
        if analysis["is_common_password"]:
            score = 0
            analysis["feedback"].append("❌ This is a commonly used password. Avoid it.")
        elif analysis["weak_patterns_detected"]:
            score = max(0, score - 2)
            analysis["feedback"].append("⚠️  Weak patterns detected (repeating/sequential characters).")
        
        if len(password) < self.min_length:
            analysis["feedback"].append(f"❌ Password must be at least {self.min_length} characters.")
        
        if not analysis["checks"]["uppercase"]:
            analysis["feedback"].append("⚠️  Add uppercase letters for better security.")
        
        if not analysis["checks"]["lowercase"]:
            analysis["feedback"].append("⚠️  Add lowercase letters for better security.")
        
        if not analysis["checks"]["digits"]:
            analysis["feedback"].append("⚠️  Add digits for better security.")
        
        if not analysis["checks"]["special_chars"]:
            analysis["feedback"].append("⚠️  Add special characters for better security.")
        
        if not analysis["feedback"]:
            analysis["feedback"].append("✅ Strong password!")
        
        analysis["score"] = min(score, 5)
        analysis["strength_level"] = self.strength_levels[analysis["score"]]
        
        return analysis
    
    def get_strength_bar(self, score: int) -> str:
        """Generate a visual strength indicator."""
        filled = "█" * score
        empty = "░" * (5 - score)
        return f"[{filled}{empty}]"


def main():
    """Interactive password strength checker."""
    checker = PasswordStrengthChecker()
    
    print("=" * 60)
    print("🔐 PASSWORD STRENGTH CHECKER")
    print("=" * 60)
    print()
    
    while True:
        password = input("Enter a password to check (or 'quit' to exit): ").strip()
        
        if password.lower() == 'quit':
            print("Goodbye!")
            break
        
        if not password:
            print("Please enter a password.\n")
            continue
        
        result = checker.analyze_password(password)
        
        print()
        print("-" * 60)
        print(f"Password Length: {result['password_length']} characters")
        print(f"Strength: {result['strength_level']} {checker.get_strength_bar(result['score'])}")
        print()
        print("Criteria Check:")
        print(f"  • Length (8+ chars): {'✅' if result['checks']['length'] else '❌'}")
        print(f"  • Uppercase: {'✅' if result['checks']['uppercase'] else '❌'}")
        print(f"  • Lowercase: {'✅' if result['checks']['lowercase'] else '❌'}")
        print(f"  • Digits: {'✅' if result['checks']['digits'] else '❌'}")
        print(f"  • Special Characters: {'✅' if result['checks']['special_chars'] else '❌'}")
        print()
        print("Feedback:")
        for feedback in result['feedback']:
            print(f"  {feedback}")
        print("-" * 60)
        print()


if __name__ == "__main__":
    main()
