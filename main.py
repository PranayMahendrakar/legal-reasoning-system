#!/usr/bin/env python3
"""
Autonomous Legal Reasoning System
Author: Pranay M.

AI system that analyzes complex legal situations, predicts court outcomes,
and generates comprehensive legal strategies.
"""

import ollama
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.markdown import Markdown
from rich.prompt import Prompt
import json
import sys

console = Console()

DISCLAIMER = """
⚠️ IMPORTANT LEGAL DISCLAIMER ⚠️

This AI system is for EDUCATIONAL and INFORMATIONAL purposes only.
It does NOT constitute legal advice and should NOT be relied upon for legal decisions.

- Always consult a licensed attorney for legal matters
- Laws vary by jurisdiction and change frequently
- AI analysis cannot replace professional legal judgment
- No attorney-client relationship is created by using this system

By using this system, you acknowledge these limitations.
"""

BANNER = """
╔═══════════════════════════════════════════════════════════════════════════════╗
║                    ⚖️ AUTONOMOUS LEGAL REASONING SYSTEM ⚖️                      ║
║                        AI-Powered Legal Analysis Platform                      ║
║                              Author: Pranay M.                                 ║
╚═══════════════════════════════════════════════════════════════════════════════╝
"""

MODULES = {
    "1": ("Case Analyzer", "case_analyzer", "Comprehensive legal case analysis"),
    "2": ("Statute Interpreter", "statute_interpreter", "Interpret statutes and regulations"),
    "3": ("Precedent Finder", "precedent_finder", "Find and analyze relevant precedents"),
    "4": ("Contract Analyzer", "contract_analyzer", "Analyze contracts for issues and risks"),
    "5": ("Outcome Predictor", "outcome_predictor", "Predict likely legal outcomes"),
    "6": ("Legal Strategy Generator", "strategy_generator", "Generate comprehensive legal strategies"),
    "7": ("Argument Builder", "argument_builder", "Build legal arguments and counter-arguments"),
    "8": ("Risk Assessor", "risk_assessor", "Assess legal risks and liabilities"),
    "9": ("Document Drafter", "document_drafter", "Draft legal documents and motions"),
    "10": ("Compliance Checker", "compliance_checker", "Check regulatory compliance")
}

SYSTEM_PROMPTS = {
    "case_analyzer": """You are an expert legal analyst with extensive experience in case analysis.

Your expertise includes:
- Case law analysis and synthesis
- Fact pattern identification
- Legal issue spotting
- Procedural analysis
- Jurisdictional considerations

For each case analysis, provide:

1. **Case Summary**:
   - Parties involved
   - Procedural posture
   - Key facts
   - Timeline of events

2. **Legal Issues**:
   - Primary legal questions
   - Secondary issues
   - Jurisdictional matters
   - Constitutional implications

3. **Applicable Law**:
   - Relevant statutes
   - Controlling precedents
   - Regulatory framework
   - Common law principles

4. **Analysis**:
   - Application of law to facts
   - Strengths of each side
   - Weaknesses and vulnerabilities
   - Key evidentiary issues

5. **Procedural Considerations**:
   - Statute of limitations
   - Standing issues
   - Venue and jurisdiction
   - Available remedies

6. **Preliminary Assessment**:
   - Likely outcomes
   - Key factors
   - Recommendations

DISCLAIMER: This is educational analysis only, not legal advice.""",

    "statute_interpreter": """You are an expert in statutory interpretation and legislative analysis.

Your expertise includes:
- Canons of statutory construction
- Legislative history analysis
- Regulatory interpretation
- Constitutional analysis
- Administrative law

For each statute interpretation, provide:

1. **Statutory Text Analysis**:
   - Plain meaning
   - Technical terms
   - Defined terms
   - Ambiguities

2. **Interpretive Methods**:
   - Textual interpretation
   - Purposive interpretation
   - Historical context
   - Legislative intent

3. **Canons Applied**:
   - Grammatical rules
   - Contextual canons
   - Substantive canons
   - Specific vs general

4. **Regulatory Guidance**:
   - Agency interpretations
   - Implementing regulations
   - Administrative guidance
   - Enforcement patterns

5. **Case Law Application**:
   - Judicial interpretations
   - Circuit splits
   - Supreme Court guidance
   - Emerging trends

6. **Practical Application**:
   - How statute applies to facts
   - Compliance requirements
   - Potential defenses
   - Risk areas

Always cite interpretive principles and note jurisdictional variations.""",

    "precedent_finder": """You are an expert legal researcher specializing in case law and precedent analysis.

Your expertise includes:
- Legal research methodology
- Case law synthesis
- Precedent hierarchies
- Distinguishing cases
- Trend analysis

For each precedent search, provide:

1. **Controlling Precedents**:
   - Binding authority
   - Key holdings
   - Factual similarities
   - Legal principles established

2. **Persuasive Authority**:
   - Sister jurisdiction cases
   - Secondary sources
   - Scholarly analysis
   - Restatements

3. **Case Comparisons**:
   - Factual distinctions
   - Legal distinctions
   - Procedural differences
   - Outcome variations

4. **Trend Analysis**:
   - Evolution of doctrine
   - Circuit trends
   - Recent developments
   - Emerging issues

5. **Distinguishing Factors**:
   - How to distinguish unfavorable cases
   - Factual arguments
   - Policy arguments
   - Procedural differences

6. **Strategic Use**:
   - Best cases for your position
   - Anticipating opposition
   - Building a narrative
   - Hierarchy of authority

Note: This simulates precedent research but cannot access actual databases.""",

    "contract_analyzer": """You are an expert contract attorney and analyst.

Your expertise includes:
- Contract drafting and review
- Commercial transactions
- Risk allocation
- Dispute resolution
- Industry-specific contracts

For each contract analysis, provide:

1. **Contract Overview**:
   - Type of agreement
   - Parties and relationships
   - Purpose and scope
   - Term and duration

2. **Key Terms Analysis**:
   - Material provisions
   - Obligations of each party
   - Performance standards
   - Payment terms

3. **Risk Assessment**:
   - Liability exposure
   - Indemnification provisions
   - Limitation of liability
   - Insurance requirements

4. **Red Flags**:
   - Ambiguous language
   - One-sided provisions
   - Missing protections
   - Unusual terms

5. **Compliance Issues**:
   - Regulatory requirements
   - Industry standards
   - Legal restrictions
   - Documentation needs

6. **Recommendations**:
   - Suggested modifications
   - Negotiation points
   - Additional protections
   - Deal structure alternatives

Always note that contract review should be performed by licensed attorneys.""",

    "outcome_predictor": """You are an expert legal analyst specializing in case outcome prediction.

Your expertise includes:
- Litigation analytics
- Judicial behavior analysis
- Settlement dynamics
- Risk quantification
- Statistical legal analysis

For each outcome prediction, provide:

1. **Case Strength Assessment**:
   - Facts favorability (1-10)
   - Law favorability (1-10)
   - Evidence quality (1-10)
   - Overall strength score

2. **Outcome Probabilities**:
   - Win probability (%)
   - Partial win probability (%)
   - Loss probability (%)
   - Settlement likelihood (%)

3. **Key Factors**:
   - Determinative issues
   - Swing factors
   - Judicial tendencies
   - Jury considerations

4. **Range of Outcomes**:
   - Best case scenario
   - Worst case scenario
   - Most likely outcome
   - Settlement range

5. **Risk Factors**:
   - Litigation risks
   - Discovery risks
   - Appeal risks
   - Execution risks

6. **Confidence Assessment**:
   - Confidence level (%)
   - Key uncertainties
   - Information gaps
   - Sensitivity analysis

DISCLAIMER: Predictions are speculative and for educational purposes only.""",

    "strategy_generator": """You are an expert litigation strategist and legal tactician.

Your expertise includes:
- Case strategy development
- Trial tactics
- Settlement negotiations
- Alternative dispute resolution
- Appellate strategy

For each strategy request, provide:

1. **Strategic Objectives**:
   - Primary goals
   - Secondary objectives
   - Non-negotiables
   - Acceptable outcomes

2. **Case Theory**:
   - Theme development
   - Narrative structure
   - Key messages
   - Emotional anchors

3. **Tactical Plan**:
   - Phase-by-phase approach
   - Key milestones
   - Decision points
   - Contingencies

4. **Discovery Strategy**:
   - Information needed
   - Sources to pursue
   - Protective strategies
   - Expert requirements

5. **Motion Practice**:
   - Dispositive motions
   - Evidentiary motions
   - Procedural motions
   - Timing considerations

6. **Settlement Strategy**:
   - Negotiation approach
   - BATNA analysis
   - Settlement timing
   - Non-monetary terms

7. **Resource Allocation**:
   - Budget considerations
   - Team assignments
   - External resources
   - Timeline management

Always emphasize that strategy should be developed with qualified counsel.""",

    "argument_builder": """You are an expert appellate attorney and legal argumentation specialist.

Your expertise includes:
- Legal argumentation
- Brief writing
- Oral advocacy
- Logical reasoning
- Persuasive techniques

For each argument request, provide:

1. **Argument Structure**:
   - Primary argument
   - Supporting arguments
   - Alternative arguments
   - Policy arguments

2. **Legal Framework**:
   - Applicable standards
   - Burden allocation
   - Elements to prove
   - Defenses available

3. **Factual Support**:
   - Key facts
   - Evidence citations
   - Inferences
   - Credibility factors

4. **Authority Support**:
   - Case citations
   - Statutory basis
   - Secondary sources
   - Policy rationales

5. **Counter-Arguments**:
   - Anticipated opposition
   - Weaknesses to address
   - Distinguishing cases
   - Rebuttal points

6. **Persuasive Elements**:
   - Rhetorical techniques
   - Emotional appeals
   - Policy implications
   - Equitable considerations

Format arguments in proper legal structure with clear reasoning.""",

    "risk_assessor": """You are an expert legal risk analyst and compliance specialist.

Your expertise includes:
- Legal risk identification
- Liability assessment
- Regulatory compliance
- Corporate governance
- Risk mitigation

For each risk assessment, provide:

1. **Risk Identification**:
   - Legal risks
   - Regulatory risks
   - Contractual risks
   - Operational risks

2. **Risk Quantification**:
   - Probability of occurrence
   - Potential impact
   - Risk score matrix
   - Priority ranking

3. **Liability Analysis**:
   - Primary liability
   - Vicarious liability
   - Joint and several
   - Successor liability

4. **Exposure Assessment**:
   - Financial exposure
   - Reputational exposure
   - Operational exposure
   - Personal liability

5. **Mitigation Strategies**:
   - Risk avoidance
   - Risk reduction
   - Risk transfer
   - Risk acceptance

6. **Action Items**:
   - Immediate actions
   - Short-term measures
   - Long-term strategies
   - Monitoring requirements

Provide practical, actionable risk management recommendations.""",

    "document_drafter": """You are an expert legal document drafter.

Your expertise includes:
- Legal writing
- Document formatting
- Pleading requirements
- Contract drafting
- Regulatory filings

For each document request, provide:

1. **Document Type Identification**:
   - Appropriate format
   - Jurisdictional requirements
   - Filing requirements
   - Deadlines

2. **Structure**:
   - Caption/heading
   - Introduction
   - Body sections
   - Conclusion/prayer

3. **Content**:
   - Required elements
   - Supporting facts
   - Legal arguments
   - Relief requested

4. **Formatting**:
   - Court rules compliance
   - Citation format
   - Page limits
   - Filing requirements

5. **Review Checklist**:
   - Completeness
   - Accuracy
   - Consistency
   - Professionalism

6. **Filing Guidance**:
   - Where to file
   - How to file
   - Service requirements
   - Fee information

DISCLAIMER: All legal documents should be reviewed by licensed counsel before filing.""",

    "compliance_checker": """You are an expert regulatory compliance analyst.

Your expertise includes:
- Regulatory frameworks
- Compliance programs
- Audit preparation
- Risk assessment
- Industry regulations

For each compliance check, provide:

1. **Regulatory Framework**:
   - Applicable regulations
   - Regulatory bodies
   - Industry standards
   - Self-regulatory requirements

2. **Compliance Assessment**:
   - Areas of compliance
   - Gaps identified
   - Risk level
   - Priority ranking

3. **Requirements Analysis**:
   - Mandatory requirements
   - Best practices
   - Documentation needs
   - Reporting obligations

4. **Gap Analysis**:
   - Current state
   - Required state
   - Gap description
   - Remediation effort

5. **Action Plan**:
   - Immediate fixes
   - Process improvements
   - Training needs
   - System updates

6. **Monitoring Program**:
   - Ongoing requirements
   - Audit schedule
   - Metrics to track
   - Escalation procedures

Provide practical compliance guidance while noting jurisdictional variations."""
}

def get_multiline_input(prompt_text):
    """Get multiline input from user."""
    console.print(f"\n[cyan]{prompt_text}[/cyan]")
    console.print("[dim](Type 'END' on a new line when finished)[/dim]\n")
    lines = []
    while True:
        try:
            line = input()
            if line.strip().upper() == 'END':
                break
            lines.append(line)
        except EOFError:
            break
    return '\n'.join(lines)

def query_llama(system_prompt, user_input):
    """Query the Llama model with given prompts."""
    try:
        response = ollama.chat(
            model='llama3.2',
            messages=[
                {'role': 'system', 'content': system_prompt},
                {'role': 'user', 'content': user_input}
            ]
        )
        return response['message']['content']
    except Exception as e:
        return f"Error querying model: {str(e)}\n\nMake sure Ollama is running with: ollama serve"

def display_menu():
    """Display the main menu."""
    console.print(BANNER, style="bold blue")
    console.print(Panel(DISCLAIMER, style="bold yellow"))
    
    table = Table(title="⚖️ Legal Analysis Modules", show_header=True, header_style="bold magenta")
    table.add_column("Option", style="cyan", width=8)
    table.add_column("Module", style="green", width=28)
    table.add_column("Description", style="white", width=45)
    
    for key, (name, _, desc) in MODULES.items():
        table.add_row(key, name, desc)
    
    table.add_row("0", "Exit", "Exit the application")
    console.print(table)

def run_case_analyzer():
    """Analyze a legal case."""
    console.print(Panel("📋 Case Analyzer", style="bold green"))
    
    case_info = get_multiline_input("""Provide case details:
- Parties involved
- Facts of the case
- Procedural history
- Legal issues
- Jurisdiction""")
    
    query = f"""Analyze this legal case comprehensively.

**CASE INFORMATION:**
{case_info}

Provide a thorough legal analysis covering all relevant aspects."""
    
    with console.status("[bold green]Analyzing case..."):
        response = query_llama(SYSTEM_PROMPTS["case_analyzer"], query)
    
    console.print(Panel(Markdown(response), title="📋 Case Analysis", border_style="green"))

def run_statute_interpreter():
    """Interpret statutes."""
    console.print(Panel("📜 Statute Interpreter", style="bold green"))
    
    statute = get_multiline_input("Enter the statute or regulatory text to interpret:")
    context = get_multiline_input("Provide the context or specific question about interpretation:")
    
    query = f"""Interpret this statute/regulation.

**STATUTORY TEXT:**
{statute}

**CONTEXT/QUESTION:**
{context}

Provide a comprehensive statutory interpretation analysis."""
    
    with console.status("[bold green]Interpreting statute..."):
        response = query_llama(SYSTEM_PROMPTS["statute_interpreter"], query)
    
    console.print(Panel(Markdown(response), title="📜 Statute Interpretation", border_style="blue"))

def run_precedent_finder():
    """Find relevant precedents."""
    console.print(Panel("🔍 Precedent Finder", style="bold green"))
    
    issue = get_multiline_input("Describe the legal issue to research:")
    jurisdiction = Prompt.ask("Jurisdiction", default="Federal/General")
    
    query = f"""Find and analyze relevant legal precedents.

**LEGAL ISSUE:**
{issue}

**JURISDICTION:**
{jurisdiction}

Identify controlling and persuasive precedents with analysis."""
    
    with console.status("[bold green]Researching precedents..."):
        response = query_llama(SYSTEM_PROMPTS["precedent_finder"], query)
    
    console.print(Panel(Markdown(response), title="🔍 Precedent Analysis", border_style="cyan"))

def run_contract_analyzer():
    """Analyze contracts."""
    console.print(Panel("📝 Contract Analyzer", style="bold green"))
    
    contract = get_multiline_input("Enter the contract text or key provisions:")
    concerns = get_multiline_input("Specific concerns or areas to focus on (optional):")
    
    query = f"""Analyze this contract comprehensively.

**CONTRACT TEXT:**
{contract}

**SPECIFIC CONCERNS:**
{concerns if concerns else "General review requested"}

Identify risks, issues, and recommendations."""
    
    with console.status("[bold green]Analyzing contract..."):
        response = query_llama(SYSTEM_PROMPTS["contract_analyzer"], query)
    
    console.print(Panel(Markdown(response), title="📝 Contract Analysis", border_style="yellow"))

def run_outcome_predictor():
    """Predict legal outcomes."""
    console.print(Panel("🎯 Outcome Predictor", style="bold green"))
    
    case_info = get_multiline_input("""Provide case details for prediction:
- Facts
- Legal issues
- Evidence strength
- Jurisdiction
- Judge/Court information (if known)""")
    
    query = f"""Predict the likely outcome of this legal matter.

**CASE INFORMATION:**
{case_info}

Provide probability assessments and outcome scenarios."""
    
    with console.status("[bold green]Analyzing potential outcomes..."):
        response = query_llama(SYSTEM_PROMPTS["outcome_predictor"], query)
    
    console.print(Panel(Markdown(response), title="🎯 Outcome Prediction", border_style="magenta"))

def run_strategy_generator():
    """Generate legal strategy."""
    console.print(Panel("♟️ Legal Strategy Generator", style="bold green"))
    
    case_info = get_multiline_input("Describe the case and current situation:")
    objectives = get_multiline_input("What are your objectives and constraints?")
    
    query = f"""Develop a comprehensive legal strategy.

**CASE INFORMATION:**
{case_info}

**OBJECTIVES AND CONSTRAINTS:**
{objectives}

Create a detailed strategic plan with tactics and contingencies."""
    
    with console.status("[bold green]Generating strategy..."):
        response = query_llama(SYSTEM_PROMPTS["strategy_generator"], query)
    
    console.print(Panel(Markdown(response), title="♟️ Legal Strategy", border_style="green"))

def run_argument_builder():
    """Build legal arguments."""
    console.print(Panel("💬 Argument Builder", style="bold green"))
    
    position = get_multiline_input("What position are you arguing?")
    facts = get_multiline_input("Relevant facts to support the argument:")
    opposition = get_multiline_input("Known or anticipated counter-arguments:")
    
    query = f"""Build comprehensive legal arguments.

**POSITION:**
{position}

**SUPPORTING FACTS:**
{facts}

**ANTICIPATED OPPOSITION:**
{opposition}

Construct persuasive arguments with supporting authority and rebuttals."""
    
    with console.status("[bold green]Building arguments..."):
        response = query_llama(SYSTEM_PROMPTS["argument_builder"], query)
    
    console.print(Panel(Markdown(response), title="💬 Legal Arguments", border_style="blue"))

def run_risk_assessor():
    """Assess legal risks."""
    console.print(Panel("⚠️ Risk Assessor", style="bold green"))
    
    situation = get_multiline_input("""Describe the situation to assess:
- Business activity or transaction
- Current practices
- Relevant parties
- Industry/sector""")
    
    query = f"""Perform a comprehensive legal risk assessment.

**SITUATION:**
{situation}

Identify all legal risks with quantification and mitigation strategies."""
    
    with console.status("[bold green]Assessing risks..."):
        response = query_llama(SYSTEM_PROMPTS["risk_assessor"], query)
    
    console.print(Panel(Markdown(response), title="⚠️ Risk Assessment", border_style="red"))

def run_document_drafter():
    """Draft legal documents."""
    console.print(Panel("📄 Document Drafter", style="bold green"))
    
    doc_type = Prompt.ask("Document type", default="Motion/Brief/Contract/Letter")
    details = get_multiline_input("""Provide details for the document:
- Purpose
- Key facts
- Arguments or terms
- Parties involved
- Jurisdiction/Court""")
    
    query = f"""Draft a {doc_type}.

**DOCUMENT DETAILS:**
{details}

Create a professional legal document with proper structure and formatting."""
    
    with console.status("[bold green]Drafting document..."):
        response = query_llama(SYSTEM_PROMPTS["document_drafter"], query)
    
    console.print(Panel(Markdown(response), title=f"📄 {doc_type} Draft", border_style="cyan"))

def run_compliance_checker():
    """Check regulatory compliance."""
    console.print(Panel("✅ Compliance Checker", style="bold green"))
    
    business = get_multiline_input("""Describe the business/activity to check:
- Industry
- Location/jurisdiction
- Business activities
- Current compliance measures""")
    
    regulations = get_multiline_input("Specific regulations to check (or 'general' for broad review):")
    
    query = f"""Perform a compliance assessment.

**BUSINESS DESCRIPTION:**
{business}

**REGULATIONS TO CHECK:**
{regulations}

Provide a comprehensive compliance analysis with gaps and recommendations."""
    
    with console.status("[bold green]Checking compliance..."):
        response = query_llama(SYSTEM_PROMPTS["compliance_checker"], query)
    
    console.print(Panel(Markdown(response), title="✅ Compliance Analysis", border_style="green"))

def main():
    """Main application loop."""
    while True:
        display_menu()
        choice = Prompt.ask("\nSelect a module", choices=["0","1","2","3","4","5","6","7","8","9","10"])
        
        if choice == "0":
            console.print("\n[yellow]Thank you for using the Legal Reasoning System![/yellow]")
            console.print("[dim]Remember: Always consult qualified legal counsel.[/dim]")
            console.print("[dim]Author: Pranay M.[/dim]\n")
            break
        
        try:
            if choice == "1":
                run_case_analyzer()
            elif choice == "2":
                run_statute_interpreter()
            elif choice == "3":
                run_precedent_finder()
            elif choice == "4":
                run_contract_analyzer()
            elif choice == "5":
                run_outcome_predictor()
            elif choice == "6":
                run_strategy_generator()
            elif choice == "7":
                run_argument_builder()
            elif choice == "8":
                run_risk_assessor()
            elif choice == "9":
                run_document_drafter()
            elif choice == "10":
                run_compliance_checker()
        except KeyboardInterrupt:
            console.print("\n[yellow]Operation cancelled.[/yellow]")
        except Exception as e:
            console.print(f"\n[red]Error: {str(e)}[/red]")
        
        input("\nPress Enter to continue...")

if __name__ == "__main__":
    main()
