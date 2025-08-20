# Banking77 Intent Classification - Label Rubric

## Purpose
This rubric defines classification guidelines for the 77 banking intent categories.
Use this during error analysis to identify when model predictions violate intent definitions.

## General Classification Principles

1. **Primary Intent Rule**: Choose the intent that addresses the customer's main goal
2. **Specificity Rule**: Use the most specific intent that matches the query
3. **Action-Oriented**: Focus on what action the customer wants to take
4. **Context Matters**: Consider implicit needs, not just explicit words

## Intent Category Guidelines

### Card-Related Intents
- card_arrival: Customer asking when new/replacement card will arrive
- card_linking: Problems connecting card to accounts, apps, or services
- card_acceptance: Questions about where cards can be used
- activate_my_card: Requests to activate new or reactivated cards
- card_about_to_expire: Concerns about upcoming card expiration
- card_delivery_estimate: Timeline questions for card shipping

### Account Management
- balance: Checking current account balance or recent balance changes
- account_closure: Requests to close accounts or information about closure
- age_limit: Age restrictions for different account types or services
- beneficiary_not_allowed: Issues with adding or managing beneficiaries

### Transfer & Payment Operations
- transfer_into_account: Moving money INTO the customer's account
- transfer_not_received_by_recipient: Outgoing transfer delivery issues
- transfer_timing: Questions about transfer processing times
- payment_failed: Failed payment transactions requiring resolution
- pending_transfer: Status of transfers in progress

### Transaction Issues
- transaction_charged_twice: Duplicate or double charges
- transaction_not_recognised: Unknown or suspicious transactions
- declined_transfer: Blocked or rejected transfer attempts
- declined_card_payment: Card payment rejections

### International & Currency
- exchange_rate: Currency conversion rates and fees
- exchange_via_app: Using mobile app for currency exchange
- exchange_charge: Fees associated with currency conversion

## Key Decision Points

**When choosing between similar intents:**
- Transfer vs Payment: Transfer = moving money; Payment = paying bills/services
- Card vs Account: Card issues are physical/digital card; Account is balance/access
- Timing vs Status: Timing = when will it happen; Status = what's happening now
- Failed vs Declined: Failed = system error; Declined = intentionally blocked

## Examples by Category

**Card Issues:**
- "When will my replacement card arrive?" → card_arrival
- "I can't add my card to Apple Pay" → card_linking
- "Does my card work in Europe?" → card_acceptance

**Account Management:**
- "What's my current balance?" → balance
- "How do I close my savings account?" → account_closure
- "What's the minimum age for this account?" → age_limit

**Transfers:**
- "I sent money but they didn't receive it" → transfer_not_received_by_recipient
- "How long do transfers take?" → transfer_timing
- "My transfer is stuck pending" → pending_transfer

## Error Analysis Usage

When reviewing misclassifications:
1. Check if the true label matches customer's primary intent
2. Verify the prediction doesn't violate specificity rules
3. Look for context clues the model might have missed
4. Identify if ambiguous queries need clearer labeling guidelines

This rubric should be updated based on error analysis findings to improve consistency.
