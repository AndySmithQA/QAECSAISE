import re

def validate_email(email):
    """
    Validates an email address and returns detailed error messages.

    Args:
        email (str): The email address to validate.

    Returns:
        tuple: A tuple containing a boolean indicating if the email is valid and a string message.
    """
    if not email:
        return False, "Email address is required."

    # Define the regex for a valid email address
    email_regex = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'

    # Check if the email matches the regex
    if not re.match(email_regex, email):
        return False, "Invalid email format. Ensure it follows 'example@domain.com'."

    # Check for common issues
    if ".." in email:
        return False, "Email address contains consecutive dots."

    if email.startswith(".") or email.endswith("."):
        return False, "Email address cannot start or end with a dot."

    if "@" not in email:
        return False, "Email address must contain an '@' symbol."

    local_part, domain_part = email.split("@", 1)

    if len(local_part) > 64:
        return False, "The local part of the email (before '@') exceeds 64 characters."

    if len(domain_part) > 255:
        return False, "The domain part of the email (after '@') exceeds 255 characters."

    if not re.match(r'^[a-zA-Z0-9.-]+$', domain_part):
        return False, "The domain part contains invalid characters."

    if domain_part.startswith("-") or domain_part.endswith("-"):
        return False, "The domain part cannot start or end with a hyphen."

    return True, "Email address is valid."

# Example usage
if __name__ == "__main__":
    test_emails = [
        "example@domain.com",
        "invalid-email@domain..com"
        ]
    for email in test_emails:
        is_valid, message = validate_email(email)
        print(f"Email: {email} - Valid: {is_valid}, Message: {message}")

        