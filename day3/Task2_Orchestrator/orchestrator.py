
# Task 2: Orchestrator and Sub-Agents

# Specialist Agent 1: Research
def research_agent(company):
    print("\n[Research Agent] Researching company...")

    return {
        "company": company,
        "industry": "Technology",
        "products": "Cloud software and AI solutions",
        "news": "Company is expanding its AI services",
        "pain_points": "Needs more customer leads"
    }


# Specialist Agent 2: Draft
def draft_agent(context):
    print("\n[Draft Agent] Preparing outreach brief...")

    return {
        "company": context["company"],
        "subject": f"Business Growth Opportunities for {context['company']}",
        "draft": (
            f"We would like to connect with {context['company']} "
            f"to discuss AI solutions and customer growth opportunities. "
            f"We believe our services can help address your business needs."
        )
    }


# Specialist Agent 3: Review
def review_agent(draft):
    print("\n[Review Agent] Reviewing outreach brief...")

    return {
        "approved": True,
        "feedback": "The brief is professional, clear and relevant.",
        "final_draft": draft["draft"]
    }


# Orchestrator
def orchestrator(company):

    print("=" * 55)
    print("ORCHESTRATOR STARTED")
    print("=" * 55)

    goal = f"Prepare an outreach brief for {company}"

    print("\nGoal:", goal)

    # Create a plan with 3 subtasks
    plan = [
        "1. Research company information",
        "2. Draft an outreach brief",
        "3. Review the outreach brief"
    ]

    print("\nORCHESTRATOR PLAN")

    for task in plan:
        print(task)

    # Step 1: Delegate research
    research_result = research_agent(company)

    # Pass only research context to the draft agent
    draft_context = {
        "company": research_result["company"],
        "industry": research_result["industry"],
        "products": research_result["products"],
        "pain_points": research_result["pain_points"]
    }

    # Step 2: Delegate drafting
    draft_result = draft_agent(draft_context)

    # Pass only the draft to the review agent
    review_context = {
        "draft": draft_result["draft"]
    }

    # Step 3: Delegate review
    review_result = review_agent(review_context)

    # Collect all outputs
    print("\n" + "=" * 55)
    print("FINAL OUTREACH BRIEF")
    print("=" * 55)

    print("Company:", company)
    print("Industry:", research_result["industry"])
    print("Products:", research_result["products"])
    print("Company News:", research_result["news"])
    print("Pain Points:", research_result["pain_points"])
    print("Subject:", draft_result["subject"])
    print("Message:", review_result["final_draft"])
    print("Review Status:", review_result["approved"])
    print("Review Feedback:", review_result["feedback"])


# Execute orchestrator
orchestrator("Acme")


# When multi-agent is better than a single agent
print("\nWHEN MULTI-AGENT IS BETTER THAN SINGLE AGENT")

print("1. When a task requires multiple different skills.")
print("2. When independent tasks can run separately.")
print("3. When specialist agents improve accuracy and quality.")
print("4. When tasks need separate context and responsibilities.")
