import json

USER_STORY = """
As a registered user, I want to reset my password using email verification
so that I can regain access to my account.
"""

# Test cases generated without API key
test_cases = {
    "user_story": USER_STORY,
    "actor": "Registered User",
    "feature": "Password Reset via Email Verification",
    "test_cases": [
        {
            "test_case_id": "TC_PWD_001",
            "test_case_title": "Successful Password Reset with Valid Email",
            "test_type": "Positive",
            "preconditions": [
                "User is registered in the system",
                "User is not logged in",
                "User has a valid email address on file"
            ],
            "test_steps": [
                "1. Navigate to login page",
                "2. Click on 'Forgot Password' link",
                "3. Enter registered email address",
                "4. Click 'Send Reset Link' button",
                "5. Check email for password reset link",
                "6. Click the reset link in email",
                "7. Enter new password",
                "8. Confirm new password",
                "9. Click 'Reset Password' button"
            ],
            "test_data": {
                "email": "user@example.com",
                "new_password": "SecurePass123!",
                "confirm_password": "SecurePass123!"
            },
            "expected_result": "Password is successfully reset and user receives confirmation message. User can login with new password."
        },
        {
            "test_case_id": "TC_PWD_002",
            "test_case_title": "Password Reset Email Sent Confirmation",
            "test_type": "Positive",
            "preconditions": [
                "User is registered in the system",
                "User has access to their email"
            ],
            "test_steps": [
                "1. Navigate to 'Forgot Password' page",
                "2. Enter valid registered email",
                "3. Click 'Send Reset Link' button",
                "4. Verify email inbox"
            ],
            "test_data": {
                "email": "testuser@domain.com"
            },
            "expected_result": "Email with reset link is sent successfully within 2 minutes. Email contains valid reset token."
        },
        {
            "test_case_id": "TC_PWD_003",
            "test_case_title": "Password Reset Link Expiration",
            "test_type": "Negative",
            "preconditions": [
                "User has requested password reset",
                "Password reset link has been sent",
                "More than 24 hours have passed"
            ],
            "test_steps": [
                "1. Wait 24+ hours after reset email is sent",
                "2. Click on the reset link from email",
                "3. Attempt to reset password"
            ],
            "test_data": {
                "link_age": "25 hours"
            },
            "expected_result": "System displays error message: 'Reset link has expired. Please request a new one.' User is redirected to password reset request page."
        },
        {
            "test_case_id": "TC_PWD_004",
            "test_case_title": "Password Reset with Non-Registered Email",
            "test_type": "Negative",
            "preconditions": [
                "User has not registered with the provided email address"
            ],
            "test_steps": [
                "1. Navigate to 'Forgot Password' page",
                "2. Enter non-registered email address",
                "3. Click 'Send Reset Link' button"
            ],
            "test_data": {
                "email": "nonexistent@example.com"
            },
            "expected_result": "System displays message: 'If this email exists in our system, a reset link will be sent.' (For security, no indication of whether email exists)"
        },
        {
            "test_case_id": "TC_PWD_005",
            "test_case_title": "Invalid Email Format",
            "test_type": "Negative",
            "preconditions": [
                "User is on 'Forgot Password' page"
            ],
            "test_steps": [
                "1. Navigate to 'Forgot Password' page",
                "2. Enter invalid email format",
                "3. Click 'Send Reset Link' button"
            ],
            "test_data": {
                "email": "invalid.email@"
            },
            "expected_result": "System displays validation error: 'Please enter a valid email address.' Button remains disabled."
        },
        {
            "test_case_id": "TC_PWD_006",
            "test_case_title": "Password Reset with Empty Email Field",
            "test_type": "Negative",
            "preconditions": [
                "User is on 'Forgot Password' page"
            ],
            "test_steps": [
                "1. Navigate to 'Forgot Password' page",
                "2. Leave email field empty",
                "3. Click 'Send Reset Link' button"
            ],
            "test_data": {
                "email": ""
            },
            "expected_result": "System displays error: 'Email field is required.' 'Send Reset Link' button is disabled."
        },
        {
            "test_case_id": "TC_PWD_007",
            "test_case_title": "Password Mismatch on Reset",
            "test_type": "Negative",
            "preconditions": [
                "User has valid reset link",
                "User is on password reset form"
            ],
            "test_steps": [
                "1. Click on reset link from email",
                "2. Enter new password: 'SecurePass123!'",
                "3. Enter confirm password: 'DifferentPass123!'",
                "4. Click 'Reset Password' button"
            ],
            "test_data": {
                "new_password": "SecurePass123!",
                "confirm_password": "DifferentPass123!"
            },
            "expected_result": "System displays error: 'Passwords do not match.' Password is not changed."
        },
        {
            "test_case_id": "TC_PWD_008",
            "test_case_title": "Password Reset with Weak Password",
            "test_type": "Negative",
            "preconditions": [
                "User has valid reset link",
                "System enforces password strength policy"
            ],
            "test_steps": [
                "1. Click on reset link from email",
                "2. Enter weak password: '123'",
                "3. Confirm weak password",
                "4. Click 'Reset Password' button"
            ],
            "test_data": {
                "password": "123"
            },
            "expected_result": "System displays error: 'Password must be at least 8 characters long and contain uppercase, lowercase, numbers, and special characters.' Password is not reset."
        },
        {
            "test_case_id": "TC_PWD_009",
            "test_case_title": "Multiple Concurrent Reset Requests",
            "test_type": "Edge",
            "preconditions": [
                "User has requested password reset"
            ],
            "test_steps": [
                "1. Request password reset for email@example.com",
                "2. Immediately request another reset for same email",
                "3. Check both reset links"
            ],
            "test_data": {
                "email": "user@example.com"
            },
            "expected_result": "Only the latest reset link is valid. Previous reset link is invalidated automatically."
        },
        {
            "test_case_id": "TC_PWD_010",
            "test_case_title": "Case Sensitivity in Email During Reset",
            "test_type": "Edge",
            "preconditions": [
                "User is registered with email: 'User@Example.com'"
            ],
            "test_steps": [
                "1. Navigate to 'Forgot Password' page",
                "2. Enter email in different case: 'user@example.com'",
                "3. Click 'Send Reset Link' button"
            ],
            "test_data": {
                "registered_email": "User@Example.com",
                "entered_email": "user@example.com"
            },
            "expected_result": "Reset email is sent successfully. System treats emails as case-insensitive."
        },
        {
            "test_case_id": "TC_PWD_011",
            "test_case_title": "Reuse of Old Password in Reset",
            "test_type": "Negative",
            "preconditions": [
                "User has valid reset link",
                "User previously used password: 'OldPass123!'"
            ],
            "test_steps": [
                "1. Click on reset link from email",
                "2. Enter old password in new password field: 'OldPass123!'",
                "3. Confirm password",
                "4. Click 'Reset Password' button"
            ],
            "test_data": {
                "old_password": "OldPass123!",
                "new_password": "OldPass123!"
            },
            "expected_result": "System displays error: 'New password cannot be the same as your previous password.' Password is not reset."
        },
        {
            "test_case_id": "TC_PWD_012",
            "test_case_title": "SQL Injection Attempt in Email Field",
            "test_type": "Negative",
            "preconditions": [
                "User is on 'Forgot Password' page"
            ],
            "test_steps": [
                "1. Navigate to 'Forgot Password' page",
                "2. Enter SQL injection payload in email field",
                "3. Click 'Send Reset Link' button"
            ],
            "test_data": {
                "email": "test@example.com' OR '1'='1"
            },
            "expected_result": "System treats input as literal string. Standard validation error is displayed for invalid email format. No database error is shown."
        },
        {
            "test_case_id": "TC_PWD_013",
            "test_case_title": "Password Reset Token Validity Across Browsers",
            "test_type": "Edge",
            "preconditions": [
                "User requested reset on Browser A",
                "Reset email sent with token"
            ],
            "test_steps": [
                "1. Request password reset on Browser A",
                "2. Receive reset email",
                "3. Open reset link in different Browser B",
                "4. Complete password reset"
            ],
            "test_data": {
                "browser_a": "Chrome",
                "browser_b": "Firefox"
            },
            "expected_result": "Password reset completes successfully across different browsers."
        },
        {
            "test_case_id": "TC_PWD_014",
            "test_case_title": "Logged-in User Password Reset",
            "test_type": "Edge",
            "preconditions": [
                "User is currently logged in",
                "User navigates to password reset"
            ],
            "test_steps": [
                "1. While logged in, navigate to 'Forgot Password' page",
                "2. Enter email address",
                "3. Click 'Send Reset Link' button"
            ],
            "test_data": {
                "email": "loggedin@example.com"
            },
            "expected_result": "System either redirects to account settings page or shows message: 'You are already logged in. Use account settings to change password.'"
        },
        {
            "test_case_id": "TC_PWD_015",
            "test_case_title": "Successful Login After Password Reset",
            "test_type": "Positive",
            "preconditions": [
                "Password has been successfully reset",
                "User has new password"
            ],
            "test_steps": [
                "1. Navigate to login page",
                "2. Enter email address",
                "3. Enter new password",
                "4. Click 'Login' button"
            ],
            "test_data": {
                "email": "user@example.com",
                "password": "NewSecurePass123!"
            },
            "expected_result": "User successfully logs in with new password. User is redirected to dashboard/home page."
        }
    ]
}

# Save output
with open("generated_test_cases.json", "w") as f:
    json.dump(test_cases, f, indent=2)

print("[SUCCESS] Test cases generated successfully!")
print(f"Total test cases generated: {len(test_cases['test_cases'])}")
