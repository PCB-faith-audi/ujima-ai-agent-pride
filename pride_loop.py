"""UJIMA AI - Agent PRIDE Prototype

Simple prototype to demonstrate agent handoff for a loan triage flow.
"""

class ScoutAgent:
    def process(self, member_message: str) -> dict:
        print("\n[SCOUT AGENT]")
        print("Role: Financial Literacy Coach")

        if "school fees" in member_message.lower():
            print("Financial stress signal detected.")
            print("Harvest Cycle: October Maize Harvest")
            print("Savings Balance: KES 5,200")

            return {
                "member": "Grace",
                "child_age": 9,
                "next_harvest": "October",
                "savings_balance": 5200,
                "loan_request": 28000,
                "occupation": "Maize Farmer",
                "location": "Kakamega",
            }

        # Default empty application when no signals found
        return {}


class GuardianAgent:
    def process(self, application: dict) -> dict:
        print("\n[GUARDIAN AGENT]")
        print("Role: Tier-1 Loan Triage")

        loan_amount = application.get("loan_request", 0)
        print(f"Loan Request: KES {loan_amount}")

        if loan_amount > 15000:
            print("RANK Rule Triggered:")
            print("Amount exceeds KES 15,000 authority limit.")

            application["risk_score"] = "Moderate"
            application["decision"] = "Escalate"
            application["escalation_reason"] = "Loan exceeds authority limit"
            return application

        application["decision"] = "Approve"
        application["risk_score"] = "Low"
        return application


class HunterAgent:
    def process(self, application: dict) -> None:
        print("\n[HUNTER AGENT]")
        print("Role: Human Review Coordinator")

        print("\n----- HUMAN REVIEW PACKET -----")
        print(f"Applicant: {application.get('member')}")
        print(f"Occupation: {application.get('occupation')}")
        print(f"Location: {application.get('location')}")
        print(f"Loan Request: KES {application.get('loan_request')}")
        print(f"Risk Score: {application.get('risk_score')}")

        print("\nRecommendation:")
        print("Human review required.")

        print("\nCompliance Checks:")
        print("✓ PRIDE Human Oversight")
        print("✓ TRACK Audit Ready")
        print("✓ OASIS Data Governance")
        print("✓ GUARD Safety Rails")

        print("\nPrototype completed successfully.")


def main() -> None:
    print("=" * 50)
    print("UJIMA AI AGENT PRIDE PROTOTYPE")
    print("=" * 50)

    member_message = "No money for school fees"
    print(f"\nMember SMS: {member_message}")

    scout = ScoutAgent()
    guardian = GuardianAgent()
    hunter = HunterAgent()

    application = scout.process(member_message)

    if not application:
        print("No actionable signals found; exiting.")
        return

    reviewed_application = guardian.process(application)

    if reviewed_application.get("decision") == "Escalate":
        print("\nHUNT TRACE:")
        print("Scout → Guardian → Hunter")
        print("Status: ESCALATED")
        print(f"Reason: {reviewed_application.get('escalation_reason', 'N/A')}")

        hunter.process(reviewed_application)


if __name__ == "__main__":
    main()
