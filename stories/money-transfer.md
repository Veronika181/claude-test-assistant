# Domestic money transfer

As a bank customer, I want to send money to another account from internet banking.

## Acceptance criteria

1. The customer enters the recipient account number, amount and an optional message for the recipient (max 140 characters).
2. The amount must be at least 0.01 CZK and at most the available balance.
3. Amounts above the daily limit of 100,000 CZK are rejected with a message showing the remaining limit for today.
4. The account number is validated (prefix, number and bank code, including the modulo-11 checksum) before the form can be submitted.
5. Every transfer must be confirmed with a one-time SMS code; after 3 wrong codes the transfer is cancelled.
6. After confirmation, the transfer appears in the transaction history with the status "Processing".
