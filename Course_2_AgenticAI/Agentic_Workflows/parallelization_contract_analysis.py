import os
from openai import OpenAI
from dotenv import load_dotenv
import threading

# Load environment variables and initialize OpenAI client
load_dotenv()
client = OpenAI(
    base_url = "https://openai.vocareum.com/v1",
    api_key=os.getenv("OPENAI_API_KEY"))

# Shared dict for thread-safe collection of agent outputs
agent_outputs = {}

# Example contract text (in a real application, this would be loaded from a file)
contract_text = """
CONSULTING AGREEMENT

This Consulting Agreement (the "Agreement") is made effective as of January 1, 2025 (the "Effective Date"), by and between ABC Corporation, a Delaware corporation ("Client"), and XYZ Consulting LLC, a California limited liability company ("Consultant").

1. SERVICES. Consultant shall provide Client with the following services: strategic business consulting, market analysis, and technology implementation advice (the "Services").

2. TERM. This Agreement shall commence on the Effective Date and shall continue for a period of 12 months, unless earlier terminated.

3. COMPENSATION. Client shall pay Consultant a fee of $10,000 per month for Services rendered. Payment shall be made within 30 days of receipt of Consultant's invoice.

4. CONFIDENTIALITY. Consultant acknowledges that during the engagement, Consultant may have access to confidential information. Consultant agrees to maintain the confidentiality of all such information.

5. INTELLECTUAL PROPERTY. All materials developed by Consultant shall be the property of Client. Consultant assigns all right, title, and interest in such materials to Client.

6. TERMINATION. Either party may terminate this Agreement with 30 days' written notice. Client shall pay Consultant for Services performed through the termination date.

7. GOVERNING LAW. This Agreement shall be governed by the laws of the State of Delaware.

8. LIMITATION OF LIABILITY. Consultant's liability shall be limited to the amount of fees paid by Client under this Agreement.

9. INDEMNIFICATION. Client shall indemnify Consultant against all claims arising from use of materials provided by Client.

10. ENTIRE AGREEMENT. This Agreement constitutes the entire understanding between the parties and supersedes all prior agreements.

IN WITNESS WHEREOF, the parties have executed this Agreement as of the date first above written.
"""

# TODO: Implement these agent classes

class LegalTermsChecker:
    """Agent that checks for problematic legal terms and clauses in contracts."""
    def run(self, contract_text):
        print("LegalTermsChecker: Analyzing contract for problematic legal terms...")
        system_prompt = (
            "You are a legal expert specializing in contract law. Review the provided "
            "contract text and identify any problematic clauses, ambiguous terms, or "
            "non-standard legal language. List your key findings."
        )
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": contract_text}
            ],
            temperature=0.2
        )
        agent_outputs["legal"] = response.choices[0].message.content

class ComplianceValidator:
    """Agent that validates regulatory and industry compliance of contracts."""
    def run(self, contract_text):
        print("ComplianceValidator: Checking regulatory and industry compliance...")
        system_prompt = (
            "You are a regulatory compliance specialist. Review the provided contract "
            "text and assess its compliance with common regulatory requirements and "
            "industry standards. Identify any gaps, missing clauses, or areas of "
            "non-compliance. List your key findings."
        )
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": contract_text}
            ],
            temperature=0.2
        )
        agent_outputs["compliance"] = response.choices[0].message.content

class FinancialRiskAssessor:
    """Agent that assesses financial risks and liabilities in contracts."""
    def run(self, contract_text):
        print("FinancialRiskAssessor: Evaluating financial risks and liabilities...")
        system_prompt = (
            "You are a financial risk analyst specializing in contract evaluation. "
            "Review the provided contract text and assess financial risks, liability "
            "exposure, payment terms, and any financial obligations that could pose "
            "risks to either party. List your key findings."
        )
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": contract_text}
            ],
            temperature=0.2
        )
        agent_outputs["financial"] = response.choices[0].message.content

class SummaryAgent:
    """Agent that synthesizes findings from all specialized agents."""
    def run(self, contract_text, inputs):
        print("SummaryAgent: Synthesizing all findings...")
        legal_findings = inputs.get("legal", "No legal analysis provided.")
        compliance_findings = inputs.get("compliance", "No compliance analysis provided.")
        financial_findings = inputs.get("financial", "No financial analysis provided.")

        system_prompt = (
            "You are a senior legal counsel. You have received analyses on a contract "
            "from legal terms, compliance, and financial risk specialists. Your task is "
            "to synthesize these findings into a single, comprehensive executive summary "
            "of the contract's overall status and key concerns."
        )
        user_prompt = (
            f"Please synthesize the following analyses of a contract into a comprehensive summary report.\n\n"
            f"Original Contract Text (for reference):\n"
            f"--- BEGIN CONTRACT TEXT ---\n{contract_text[:500]}...\n--- END CONTRACT TEXT ---\n\n"
            f"Legal Terms Analysis:\n{legal_findings}\n\n"
            f"Compliance Validation:\n{compliance_findings}\n\n"
            f"Financial Risk Assessment:\n{financial_findings}\n\n"
            f"Provide a consolidated executive summary identifying key issues and an overall assessment."
        )
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            temperature=0.3
        )
        return response.choices[0].message.content

# Main function to run all agents in parallel
def analyze_contract(contract_text):
    """Run all agents in parallel and summarize their findings."""
    # 1. Create agent instances
    legal_checker = LegalTermsChecker()
    compliance_validator = ComplianceValidator()
    financial_assessor = FinancialRiskAssessor()
    summary_creator = SummaryAgent()

    # 2. Run specialists in parallel using threading
    threads = [
        threading.Thread(target=legal_checker.run, args=(contract_text,)),
        threading.Thread(target=compliance_validator.run, args=(contract_text,)),
        threading.Thread(target=financial_assessor.run, args=(contract_text,)),
    ]
    for t in threads:
        t.start()
    for t in threads:
        t.join()

    # 3. Outputs already collected in agent_outputs by each agent's run method
    # 4. Generate summary
    final_report = summary_creator.run(contract_text, agent_outputs)

    # 5. Return final analysis
    return final_report

if __name__ == "__main__":
    print("Enterprise Contract Analysis System")
    print("Analyzing contract...")
    
    # TODO: Call the analyze_contract function and print results
    final_analysis = analyze_contract(contract_text)
    print("\n=== FINAL CONTRACT ANALYSIS ===\n")
    print(final_analysis)