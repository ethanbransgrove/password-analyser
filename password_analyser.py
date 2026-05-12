import re

class PasswordAnalyser():
    common_passwords = None

    def __init__(self, password=None):
            self.password = password

    def check_length(self, password):
        """ Checks if the password is a good length """
        if len(password) >= 16:
            return "Password length is strong"
        elif len(password) >= 12:
            return "Password length is okay"
        else:
            return "password length is weak. Please choose a longer password"
    
    def check_character_diversity(self, password):
        """ Checks if the password is diverse enough """
        issues = []
    
        if not any(char.isdigit() for char in password):
            issues.append("Missing numbers")
        if not any(char.isupper() for char in password):
            issues.append("Missing uppercase letters")
        if not any(char.islower() for char in password):
            issues.append("Missing lowercase letters")
        if not any(not char.isalnum() for char in password):
            issues.append("Missing symbol characters")
        
        if issues:
            return "Character diversity issues: " + ", ".join(issues)
        else:
            return "Character diversity is strong"
    
    def check_patterns(self, password):
        """ Checks for patterns """
        issues = []
        password_lower = password.lower()
        
        keyboard_patterns = ['qwerty', 'asdf', 'zxcv', 'qwertz']
        for pattern in keyboard_patterns:
            if pattern in password_lower or pattern[::-1] in password_lower:
                issues.append(f"Contains keyboard pattern: {pattern}")
                break
        
        for i in range(len(password) - 3):
            if password[i:i+4].isdigit():
                digits = password[i:i+4]
                # Check if sequential
                is_ascending = all(int(digits[j+1]) - int(digits[j]) == 1 
                                for j in range(3))
                is_descending = all(int(digits[j]) - int(digits[j+1]) == 1 
                                for j in range(3))
                if is_ascending or is_descending:
                    issues.append(f"Contains sequential numbers: {digits}")
                    break
        
        if re.search(r'abcd|bcde|cdef|defg|efgh|fghi|ghij|hijk|ijkl|jklm|klmn|lmno|mnop|nopq|opqr|pqrs|qrst|rstu|stuv|tuvw|uvwx|vwxy|wxyz', password_lower):
            issues.append("Contains sequential letters")

        if re.search(r'dcba|edcb|fedc|gfed|hgfe|ihgf|jihg|kjih|lkji|mlkj|nmlk|onml|ponm|qpon|rqpo|srqp|tsrq|utsr|vuts|wvut|xwvu|yxwv|zyxw', password_lower):
            issues.append("Contains reversed sequential letters")
        
        if issues:
            return "Pattern issues detected: " + ", ".join(issues)
        else:
            return "No common patterns detected"

    def check_repetition(self, password):
        """ Checks for repetition """
        issues = []
        
        if re.search(r'(.)\1{2,}', password):
            issues.append("Contains repeated characters (3+)")
        
        if re.search(r'(.{2,3})\1+', password):
            issues.append("Contains repeated pattern")
        
        if issues:
            return "Repetition detected: " + ", ".join(issues)
        else:
            return "No suspicious repetition"
    
    def check_common_passwords(self, password):
        """ Checks against common passwords """
        common = {'password', '123456', 'qwerty', 'abc123', 'password123', 
              'admin', 'letmein', 'welcome', 'monkey', '1234567890'}
    
        if password.lower() in common:
            return "This is a commonly used password - very weak!"
        else:
            return "Not in common password list"


    def analyse(self, password):
        """ Analyses the password """
        output = ""
        output += "=" * 50 + "\n"
        output += f"ANALYZING PASSWORD: {'*' * len(password)}\n"
        output += "=" * 50 + "\n"
        
        results = []
        
        results.append(("Length", self.check_length(password)))
        results.append(("Diversity", self.check_character_diversity(password)))
        results.append(("Patterns", self.check_patterns(password)))
        results.append(("Repetition", self.check_repetition(password)))
        results.append(("Common", self.check_common_passwords(password)))
        
        for category, result in results:
            output += f"\n[{category}]\n"
            output += f"  {result}\n"
        
        output += "\n" + "=" * 50 + "\n"
        output += "OVERALL VERDICT:\n"
        verdict = self._calculate_verdict(results)
        output += verdict + "\n"
        output += "=" * 50 + "\n"

        return output

    def _calculate_verdict(self, results):
        """ Creates a verdict based on all the checks """
        issues = []
        for category, result in results:
            result_lower = result.lower()
            if any(word in result_lower for word in ['weak', 'issue', 'commonly used', 'missing']) or \
            ('detected' in result_lower and 'no' not in result_lower):
                issues.append(category)
        
        if len(issues) == 0:
            return "✓ STRONG PASSWORD - All checks passed!"
        elif len(issues) <= 2:
            return f"⚠ MODERATE PASSWORD - Issues found in: {', '.join(issues)}"
        else:
            return f"✗ WEAK PASSWORD - Multiple issues found in: {', '.join(issues)}"