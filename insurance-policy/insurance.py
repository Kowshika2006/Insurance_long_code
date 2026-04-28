from datetime import datetime
import math


class Customer:
    def __init__(self, customer_id, name, age,kycstatus):
        self.customer_id = customer_id
        self.name = name
        self.age = age
        self.kycstatus = kycstatus
        self.policies = []
        self.claims = []
        self.agent = None

    def assign_agent(self, agent):
        self.agent = agent
        agent.customers.append(self)


class Agent:
    def __init__(self, agent_id, name):
        self.agent_id = agent_id
        self.name = name
        self.policies = []
        self.customers = []


class Policy:
    def __init__(self, policy_id, coverage_amount, customer, agent):
        self.policy_id = policy_id
        self.coverage_amount = coverage_amount
        self.customer = customer
        self.agent = agent
        self.premium = None
        self.underwriting = None
        self.claims = []
        self.status = "Inactive"
        self.start_date = datetime.now()
        self.end_date = None

        customer.policies.append(self)
        agent.policies.append(self)


class Premium:
    def __init__(self, base, final, no_claim_years, conditions):
        self.base_premium = base
        self.final_premium = final
        self.no_claim_years = no_claim_years
        self.conditions = conditions


class Claim:
    def __init__(self, claim_id, policy, amount):
        self.claim_id = claim_id
        self.policy = policy
        self.amount = amount
        self.status = "Pending"
        self.date = datetime.now()

        policy.claims.append(self)
        policy.customer.claims.append(self)


class Underwriting:
    def __init__(self, risk_score, approved):
        self.risk_score = risk_score
        self.approved = approved



class RiskEngine:

    def calculate_premium(self, customer, policy, conditions, no_claim_years):

        
        base = policy.coverage_amount * 0.005

      
        age_factor = 0
        if 36 <= customer.age <= 50:
            age_factor = 0.5 * base
        elif 51 <= customer.age <= 60:
            age_factor = 1 * base
        elif customer.age > 60:
            age_factor = 2 * base

        pre_existing = conditions * 500

        discount = base * 0.05 * no_claim_years

        final = base + age_factor + pre_existing - discount

        final = round(final / 10) * 10

        return base, final

    def evaluate_risk(self, customer, conditions):
        risk_score = customer.age + (conditions * 10)

        approved = risk_score < 100  # simple rule
        return Underwriting(risk_score, approved)



def create_policy(policy_id, coverage, customer, agent, conditions, no_claim_years):
    policy = Policy(policy_id, coverage, customer, agent)

    engine = RiskEngine()

    # Underwriting
    underwriting = engine.evaluate_risk(customer, conditions)
    policy.underwriting = underwriting

    if not underwriting.approved:
        print("Policy Rejected due to high risk ")
        return policy

    # Premium calculation
    base, final = engine.calculate_premium(customer, policy, conditions, no_claim_years)
    policy.premium = Premium(base, final, no_claim_years, conditions)

    policy.status = "Active"
    print("Policy Created Successfully ")
    return policy


def make_claim(claim_id, policy, amount):
    claim = Claim(claim_id, policy, amount)

    # simple approval logic
    if amount <= policy.coverage_amount:
        claim.status = "Approved"
    else:
        claim.status = "Rejected"

    print(f"Claim {claim.status} for amount ₹{amount}")
    return claim


def renew_policy(policy, conditions, no_claim_years):
    engine = RiskEngine()

    base, final = engine.calculate_premium(policy.customer, policy, conditions, no_claim_years)
    policy.premium = Premium(base, final, no_claim_years, conditions)

    policy.start_date = datetime.now()
    print("Policy Renewed")



if __name__ == "__main__":

   
    cust = Customer(1, "Kowshika", 45, 0)
    agent = Agent(101, "Agent Ravi")

    cust.assign_agent(agent)

  
    policy = create_policy(
        policy_id=1001,
        coverage=500000,
        customer=cust,
        agent=agent,
        conditions=2,
        no_claim_years=3
    )

    if policy.status == "Active":
        print("\nPREMIUM DETAILS")
        print("\npolicy num: 4 , date : 23.04.2026")
        print("Base Premium:", policy.premium.base_premium)
        print("Final Premium:", policy.premium.final_premium)

      
        claim = make_claim(1, policy, 200000)

       
        renew_policy(policy, conditions=1, no_claim_years=4)

        print("\nAFTER RENEWAL")
        print("New Premium:", policy.premium.final_premium)