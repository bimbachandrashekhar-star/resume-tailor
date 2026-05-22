#!/usr/bin/env python
import sys
import warnings

from datetime import datetime

from resume_tailor.crew import ResumeTailor

warnings.filterwarnings("ignore", category=SyntaxWarning, module="pysbd")

# This main file is intended to be a way for you to run your
# crew locally, so refrain from adding unnecessary logic into this file.
# Replace with inputs you want to test with, it will automatically
# interpolate any tasks and agents information

jd_text = """
Strong hands-on experience with Microsoft Azure Administration Experience managing Azure services such as VMs, App Services, Storage, Networking Good understanding of Azure AD, IAM, and security concepts Experience with Azure Backup, Site Recovery, and monitoring tools Knowledge of networking concepts (VNet, NSG, VPN, Load Balancer) Basic scripting knowledge (PowerShell/Azure CLI) Understanding of cloud cost management and optimization Experience working in production support environments

Administer and support Microsoft Azure environments including compute, storage, and networking services Provision, configure, and manage Azure Virtual Machines, Storage Accounts, VNets, and Load Balancers Monitor Azure resources for performance, availability, and security using Azure Monitor and Log Analytics Implement and manage Azure Active Directory, RBAC, and access controls Perform backup, recovery, and disaster recovery operations using Azure services Apply security best practices, patches, and compliance standards Troubleshoot and resolve Azure infrastructure and connectivity issues Support cloud migration and optimization initiatives Maintain documentation, SOPs, and operational runbooks Work collaboratively in an Agile / ITIL-based support model

Microsoft Azure Administration Azure Compute, Storage & Networking Azure Active Directory & RBAC Monitoring & Troubleshooting Cloud Operations
"""

resume_text = """
Muhammed Sahal KS
Azure Platform Engineer — Cloud Infrastructure — DevSecOps
muhammedsahalks@gmail.com — +91 6282543376 — LinkedIn — GitHub
Results-driven Azure Platform Engineer specializing in designing, securing, and maintaining scalable cloud infrastructure for AI and
MLworkloads. Expert in Azure DevOps, Infrastructure as Code (Terraform), and strict data governance. Proven ability to implement
comprehensive CI/CD pipelines, enforce Entra ID RBAC controls, and ensure compliance with GxP requirements in regulated
environments. Highly proactive with strong attention to detail, optimizing cloud costs while delivering resilient Azure architecture.
Technical Skills
Azure Ecosystem: Azure AI Foundry, Azure OpenAI Service, AKS, Azure AI Search, Azure Cost Management
DevOps & IaC: Azure DevOps, Terraform, Kubernetes, Docker, GitHub Actions, GitLab CI/CD, CI/CD Pipelines
Security & Identity: Azure Entra ID, RBAC, GxP Compliance, Audit Logging, Private Endpoints, Azure Key Vault
Integrations & Tools: Agent 365, SharePoint/ERP Integrations, Log Analytics, Azure Monitor, Python, Bash
Experience
ZyroSoft
Azure Platform Engineer
Calicut, India
Feb 2026– Present– Architected Azure AI infrastructure utilizing Terraform to provision and manage Azure OpenAI Service, Azure AI
Foundry, and Azure Kubernetes Service (AKS) for enterprise ML workloads.– Enforced strict GxP compliance and data governance by managing identity access controls via Azure Entra ID,
implementing fine-grained RBAC, and standardizing comprehensive audit logging across all environments.– Optimized monthly cloud expenditures by 25% by configuring proactive cost controls, billing alerts, and security
guardrails within Azure Cost Management.– Streamlined AI model updates and deployment by building resilient Azure DevOps CI/CD pipelines, supporting Agent
365 management protocols and deep integrations with enterprise applications (SharePoint, ERP).– Authored detailed runbooks and SOPs to guarantee platform operability, contributing directly to validation documentation
required for highly regulated pharmaceutical industry standards.
HeapTrace Technology
DevSecOps Engineer Trainee
Pune, India
Sep 2025– Jan 2026– Architected highly available cloud infrastructure resolving 30+ critical vulnerabilities by applying proactive security
methodologies and Shift-Left principles to containerized workloads.– Secured software supply chains by engineering CI/CD pipelines integrated with continuous container scanning, secret
detection, and automated threat assessment tools.– Improved cloud security posture by configuring robust IAM least-privilege policies, strict VPC/VNet segmentation, and
centralized monitoring dashboards.
MaxFuture BridgeSkill LLP
DevOps Engineer Intern
Kerala, India
Sep 2024– Feb 2025– Accelerated secure release deployment speed by 30% by developing and maintaining automated CI/CD pipelines for
application delivery and testing methodologies.– Standardized secure cloud provisioning across development environments by designing reusable Infrastructure as Code
(IaC) templates utilizing Terraform.
Projects
GxP-Compliant Azure AI Platform & Enterprise Integration– Designed a secure, scalable foundation for AI workloads leveraging Azure OpenAI and Azure AI Search deployed within AKS.– Leveraged Agent 365 capabilities to establish secure AI Agent management protocols, seamlessly integrating AI models with
customer enterprise applications including ERP and SharePoint systems.– Secured data pipelines utilizing Azure Private Link and Entra ID RBAC, ensuring zero public internet exposure to satisfy strict
pharmaceutical regulatory (GxP) data privacy requirements.
Azure Platform Governance & Cost Optimization Automation– Implemented aggressive cost-control guardrails via Azure Cost Management, defining threshold limits that automatically
escalated budgetary anomalies and optimized API token consumption.– Configured centralized audit logging across all AI services using Log Analytics Workspace, ensuring complete infrastructure
traceability and supporting long-term compliance audits.– Engineered robust Azure DevOps CI/CD pipelines to automate AI agent deployment and model updates, reducing environment
provisioning time by 60% through Terraform IaC.
Education
Centre for Development of Advanced Computing (CDAC)
PG-DITISS — GPA: 8.0
College of Engineering Vadakara
Pune, India
2025
Kerala, India
B.Tech in Information Technology — GPA: 6.37
Certifications
2024
Microsoft Career Essentials: Data Analysis & Generative AI
"""
def run():
    """
    Run the crew.
    """
    inputs = {"topic": "AI LLMs", "jd_text": jd_text, "resume_text": resume_text}
    
    try:
        ResumeTailor().crew().kickoff(inputs=inputs)
        print(result)
    except Exception as e:
        raise Exception(f"An error occurred while running the crew: {e}")


def train():
    """
    Train the crew for a given number of iterations.
    """
    inputs = {
        "topic": "AI LLMs",
        'current_year': str(datetime.now().year)
    }
    try:
        ResumeTailor().crew().train(n_iterations=int(sys.argv[1]), filename=sys.argv[2], inputs=inputs)

    except Exception as e:
        raise Exception(f"An error occurred while training the crew: {e}")

def replay():
    """
    Replay the crew execution from a specific task.
    """
    try:
        ResumeTailor().crew().replay(task_id=sys.argv[1])

    except Exception as e:
        raise Exception(f"An error occurred while replaying the crew: {e}")

def test():
    """
    Test the crew execution and returns the results.
    """
    inputs = {
        "topic": "AI LLMs",
        "current_year": str(datetime.now().year)
    }

    try:
        ResumeTailor().crew().test(n_iterations=int(sys.argv[1]), eval_llm=sys.argv[2], inputs=inputs)

    except Exception as e:
        raise Exception(f"An error occurred while testing the crew: {e}")

def run_with_trigger():
    """
    Run the crew with trigger payload.
    """
    import json

    if len(sys.argv) < 2:
        raise Exception("No trigger payload provided. Please provide JSON payload as argument.")

    try:
        trigger_payload = json.loads(sys.argv[1])
    except json.JSONDecodeError:
        raise Exception("Invalid JSON payload provided as argument")

    inputs = {
        "crewai_trigger_payload": trigger_payload,
        "topic": "",
        "current_year": ""
    }

    try:
        result = ResumeTailor().crew().kickoff(inputs=inputs)
        return result
    except Exception as e:
        raise Exception(f"An error occurred while running the crew with trigger: {e}")
