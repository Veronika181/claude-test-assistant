# Password reset

As a registered user who forgot my password, I want to reset it by email, so that I can log in again.

## Acceptance criteria

1. The user enters an email address on the "Forgot password" page and submits the form.
2. For security, the page shows the same confirmation message whether or not the email is registered.
3. A registered user receives an email with a one-time reset link that expires after 30 minutes.
4. The reset link can be used only once.
5. The new password must have at least 12 characters and contain a letter and a digit, and must differ from the current password.
6. After a successful reset, all other active sessions of the user are signed out.
7. After 5 reset requests for the same email within one hour, further requests are blocked for one hour.
