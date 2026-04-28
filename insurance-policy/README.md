
# Insurance Management System

## Problem Statement

Design a system to manage insurance policies, premium payments, claims processing, underwriting, and policy renewals.

The system should handle:

* Customer and Agent relationships
* Policy creation and management
* Premium calculation based on rules
* Claim processing
* Underwriting decisions
* Policy renewal


## Approach / Logic Used

### Object-Oriented Design

The system is designed using OOP concepts:

* **Customer** → Holds policy and claim details
* **Agent** → Manages policies
* **Policy** → Central entity connecting all modules
* **Premium** → Stores premium details
* **Claim** → Handles claim requests
* **Underwriting** → Risk evaluation
* **RiskEngine** → Business logic for premium and risk


### Premium Calculation Logic

* **Base Premium** = Coverage Amount × 0.5%

* **Age Factor**:

  * 18–35 → 0
  * 36–50 → +0.5 × base
  * 51–60 → +1 × base
  * 61+ → +2 × base

* **Pre-existing Conditions**:

  * ₹500 per condition per year

* **No-Claim Bonus**:

  * 5% discount per claim-free year

* **Final Premium**:

  * Sum of all factors
  * Rounded to nearest ₹10


### Underwriting Logic

* Risk Score = Age + (Conditions × 10)
* Policy approved if risk score < 100


### Claim Processing

* Claim approved if amount ≤ coverage amount
* Otherwise rejected


### Policy Renewal

* Premium recalculated
* No-claim bonus applied


## Steps to Execute the Code

python insurance.py


## Output

* Policy creation
* Premium details
* Claim processing
* Policy renewal updates


## Notes

* Code is tested and runs without errors
* Uses simple Python OOP concepts
* Easy to extend (API, database, UI)

