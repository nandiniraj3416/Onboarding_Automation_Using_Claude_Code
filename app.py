import streamlit as st
from datetime import datetime, timedelta

# Page configuration
st.set_page_config(
    page_title="AI-Powered Employee Onboarding System",
    page_icon="👋",
    layout="wide"
)

# Title and description
st.title("👋 AI-Powered Employee Onboarding System")
st.markdown("---")

# Input section
st.header("Employee Information")
col1, col2, col3 = st.columns(3)

with col1:
    employee_name = st.text_input("Employee Name", placeholder="John Doe")

with col2:
    role = st.selectbox(
        "Role",
        ["", "Software Engineer", "Product Manager", "Data Scientist", "Designer",
         "Marketing Manager", "Sales Representative", "HR Specialist", "Finance Analyst"]
    )

with col3:
    department = st.selectbox(
        "Department",
        ["", "Engineering", "Product", "Data & Analytics", "Design",
         "Marketing", "Sales", "Human Resources", "Finance"]
    )

# Submit button
submit_button = st.button("Generate Onboarding Package", type="primary", use_container_width=True)

# Generate content when button is clicked
if submit_button:
    if not employee_name or not role or not department:
        st.error("Please fill in all fields before submitting.")
    else:
        st.markdown("---")

        # 1. Welcome Email
        st.header("📧 Welcome Email")
        with st.container():
            st.markdown(f"""
**Subject:** Welcome to the Team, {employee_name}!

Dear {employee_name},

Welcome to our company! We are thrilled to have you join us as a {role} in the {department} department.

Your first day is just around the corner, and we want to ensure you have a smooth and exciting start. This onboarding package contains everything you need to know about your first week, required documentation, IT access, and training resources.

We believe your skills and experience will be a valuable addition to our team, and we look forward to seeing the great things you'll accomplish here.

If you have any questions or concerns before your start date, please don't hesitate to reach out to the HR team.

Once again, welcome aboard!

Best regards,
The {department} Team & HR Department
            """)

        st.markdown("---")

        # 2. 7-Day Onboarding Plan
        st.header("📅 7-Day Onboarding Plan")

        start_date = datetime.now()

        onboarding_plans = {
            "Day 1": [
                "Complete HR orientation and paperwork",
                "IT setup: laptop, email, and system access",
                "Office tour and meet the team",
                "Review company handbook and policies",
                f"Meet with {department} department head"
            ],
            "Day 2": [
                "Deep dive into role responsibilities",
                "Introduction to key stakeholders",
                "Review current projects and priorities",
                "Set up necessary software and tools",
                "Schedule 1-on-1s with team members"
            ],
            "Day 3": [
                "Shadow team members on daily tasks",
                "Review department processes and workflows",
                "Begin assigned training modules",
                "Explore company systems and databases",
                "Attend team standup/meetings"
            ],
            "Day 4": [
                "Start working on first assignment",
                "Continue training modules",
                "Meet with cross-functional teams",
                "Review performance expectations",
                "Q&A session with manager"
            ],
            "Day 5": [
                "Progress check on first assignment",
                "Complete mandatory compliance training",
                "Participate in team activities",
                "Review feedback and ask questions",
                "End-of-week sync with manager"
            ],
            "Day 6-7": [
                "Complete any remaining training",
                "Review and reflect on first week",
                "Prepare questions for week 2",
                "Connect with mentor/buddy",
                "Celebrate your first week!"
            ]
        }

        for day, tasks in onboarding_plans.items():
            with st.expander(f"**{day}**", expanded=True):
                for task in tasks:
                    st.markdown(f"- {task}")

        st.markdown("---")

        # 3. Required Documents Checklist
        st.header("📋 Required Documents Checklist")

        required_docs = [
            "Government-issued photo ID (driver's license or passport)",
            "Social Security card or proof of eligibility to work",
            "Completed I-9 Employment Eligibility Verification form",
            "Signed offer letter and employment agreement",
            "W-4 tax withholding form",
            "Direct deposit authorization form",
            "Emergency contact information form",
            "Benefits enrollment forms (health, dental, vision, 401k)",
            "Non-disclosure agreement (NDA)",
            "Code of conduct acknowledgment",
            "Employee handbook acknowledgment",
            "Background check authorization (if not completed)"
        ]

        col1, col2 = st.columns(2)

        with col1:
            for i, doc in enumerate(required_docs[:6]):
                st.checkbox(doc, key=f"doc_{i}")

        with col2:
            for i, doc in enumerate(required_docs[6:], start=6):
                st.checkbox(doc, key=f"doc_{i}")

        st.markdown("---")

        # 4. IT Access Checklist (Department-specific)
        st.header("💻 IT Access Checklist")

        # Base access for all employees
        base_access = [
            "Company email account",
            "VPN access",
            "Slack/Communication platform",
            "Calendar system",
            "Password manager",
            "Document management system",
            "HR portal access"
        ]

        # Department-specific access
        dept_access = {
            "Engineering": [
                "GitHub/GitLab repository access",
                "Development environment setup",
                "CI/CD pipeline access",
                "Cloud platform credentials (AWS/Azure/GCP)",
                "API documentation access",
                "Issue tracking system (Jira/Linear)",
                "Code review tools",
                "Staging/development server access"
            ],
            "Product": [
                "Product management tools (Jira/Asana)",
                "Analytics platforms (Mixpanel/Amplitude)",
                "Design tools (Figma/Sketch)",
                "User research tools",
                "Roadmap software",
                "Customer feedback platforms"
            ],
            "Data & Analytics": [
                "Database access (SQL/NoSQL)",
                "Data warehouse access",
                "BI tools (Tableau/Looker/Power BI)",
                "Analytics platforms",
                "Python/R environment setup",
                "Data pipeline tools",
                "Cloud storage access"
            ],
            "Design": [
                "Figma/Sketch/Adobe Creative Cloud",
                "Design system access",
                "Prototype tools",
                "Asset management system",
                "Font libraries",
                "Stock photo subscriptions"
            ],
            "Marketing": [
                "CRM system (Salesforce/HubSpot)",
                "Email marketing platform",
                "Social media management tools",
                "Analytics tools (Google Analytics)",
                "Content management system",
                "Marketing automation platform",
                "SEO tools"
            ],
            "Sales": [
                "CRM system (Salesforce)",
                "Sales enablement platform",
                "Demo environment access",
                "Proposal software",
                "Contract management system",
                "Lead generation tools",
                "Customer database access"
            ],
            "Human Resources": [
                "HRIS system (Workday/BambooHR)",
                "Applicant tracking system",
                "Performance management platform",
                "Benefits administration system",
                "Time tracking system",
                "Employee survey tools",
                "Learning management system"
            ],
            "Finance": [
                "Accounting software (QuickBooks/NetSuite)",
                "Expense management system",
                "Financial reporting tools",
                "Payroll system access",
                "Banking platform access",
                "Budget planning software",
                "Invoice management system"
            ]
        }

        col1, col2 = st.columns(2)

        with col1:
            st.subheader("Base Access")
            for access in base_access:
                st.checkbox(access, key=f"base_{access}")

        with col2:
            st.subheader(f"{department}-Specific Access")
            dept_tools = dept_access.get(department, [])
            for access in dept_tools:
                st.checkbox(access, key=f"dept_{access}")

        st.markdown("---")

        # 5. FAQs for New Employees
        st.header("❓ Frequently Asked Questions")

        faqs = {
            "What are the working hours?": "Our standard working hours are 9:00 AM to 5:00 PM, Monday through Friday. However, we offer flexible working arrangements depending on your role and team needs.",

            "What is the dress code?": "We maintain a business casual dress code. Feel free to dress comfortably while maintaining a professional appearance. Remote employees can dress casually during video calls.",

            "How do I request time off?": "Time off requests should be submitted through the HR portal at least two weeks in advance. For urgent matters, contact your manager and HR directly.",

            "When do I get paid?": "Payroll is processed bi-weekly on alternating Fridays. Your first paycheck will be issued on the next pay cycle after your start date.",

            "What benefits am I eligible for?": "You're eligible for health insurance, dental, vision, 401(k) with company match, PTO, and other benefits starting from your first day. Details are available in your benefits enrollment package.",

            "Who do I contact for IT issues?": "For technical issues, submit a ticket through the IT help desk portal or email support@company.com. For urgent matters, contact the IT helpline.",

            "Is there a mentorship program?": "Yes! You'll be assigned a buddy/mentor from your team who will help you navigate your first few months and answer any questions you may have.",

            "How do performance reviews work?": "We conduct performance reviews quarterly. Your manager will schedule regular 1-on-1s to discuss your progress, goals, and provide feedback.",

            "What learning opportunities are available?": "We provide access to online learning platforms, conference budgets, certification reimbursement, and internal training programs. Discuss your development goals with your manager.",

            "Where can I find company policies?": "All company policies are available in the employee handbook, accessible through the HR portal. You'll receive login credentials on your first day."
        }

        for question, answer in faqs.items():
            with st.expander(question):
                st.write(answer)

        st.markdown("---")

        # 6. Training Resources (Role-specific)
        st.header("📚 Training Resources")

        # General training for all employees
        general_training = [
            "Company Culture and Values - 30 mins",
            "Compliance and Ethics Training - 45 mins",
            "Information Security Awareness - 1 hour",
            "Diversity and Inclusion Training - 45 mins",
            "Workplace Safety - 30 mins",
            "Communication Best Practices - 30 mins"
        ]

        # Role-specific training
        role_training = {
            "Software Engineer": [
                "Code Review Best Practices",
                "Company Coding Standards and Style Guide",
                "CI/CD Pipeline Overview",
                "Architecture Deep Dive",
                "Testing and Quality Assurance",
                "Security Best Practices for Developers",
                "Git Workflow and Version Control",
                "Technical Documentation Writing",
                "Recommended: Clean Code by Robert Martin",
                "Recommended: System Design Interview Course"
            ],
            "Product Manager": [
                "Product Development Lifecycle",
                "Roadmap Planning and Prioritization",
                "User Story Writing Workshop",
                "Data-Driven Decision Making",
                "Stakeholder Management",
                "Agile/Scrum Methodologies",
                "Product Analytics Tools Training",
                "Customer Interview Techniques",
                "Recommended: Inspired by Marty Cagan",
                "Recommended: Product Management Certification"
            ],
            "Data Scientist": [
                "Data Infrastructure Overview",
                "SQL Best Practices",
                "Machine Learning Model Deployment",
                "Data Privacy and Ethics",
                "A/B Testing Framework",
                "Statistical Analysis Methods",
                "Python/R for Data Science",
                "Data Visualization Best Practices",
                "Recommended: Hands-On Machine Learning",
                "Recommended: Statistics and ML Courses"
            ],
            "Designer": [
                "Design System Guidelines",
                "User Research Methods",
                "Accessibility Standards (WCAG)",
                "Prototyping Tools Training",
                "Design Thinking Workshop",
                "Brand Guidelines and Style Guide",
                "Collaboration with Engineering",
                "Design Critique Best Practices",
                "Recommended: Don't Make Me Think",
                "Recommended: UX Design Certification"
            ],
            "Marketing Manager": [
                "Brand Guidelines and Messaging",
                "Marketing Automation Platform Training",
                "Content Strategy Workshop",
                "SEO and SEM Best Practices",
                "Social Media Strategy",
                "Campaign Analytics and Reporting",
                "Lead Generation Techniques",
                "Marketing Budget Management",
                "Recommended: Content Marketing Certification",
                "Recommended: Digital Marketing Courses"
            ],
            "Sales Representative": [
                "Sales Process and Methodology",
                "CRM System Training",
                "Product Knowledge Deep Dive",
                "Sales Pitch and Demo Techniques",
                "Objection Handling Workshop",
                "Negotiation Skills Training",
                "Customer Relationship Management",
                "Territory Planning and Management",
                "Recommended: The Challenger Sale",
                "Recommended: Sales Enablement Certification"
            ],
            "HR Specialist": [
                "HRIS System Training",
                "Recruitment and Interviewing Best Practices",
                "Employee Relations and Conflict Resolution",
                "Performance Management Systems",
                "Employment Law and Compliance",
                "Benefits Administration",
                "Onboarding and Offboarding Procedures",
                "Diversity and Inclusion Programs",
                "Recommended: SHRM Certification",
                "Recommended: HR Management Courses"
            ],
            "Finance Analyst": [
                "Financial Systems Overview",
                "Financial Reporting Standards",
                "Budgeting and Forecasting",
                "Excel Advanced Functions",
                "Financial Modeling Techniques",
                "Expense Management Procedures",
                "Audit and Compliance Requirements",
                "Month-End Close Procedures",
                "Recommended: CFA/CPA Study Materials",
                "Recommended: Financial Analysis Certification"
            ]
        }

        col1, col2 = st.columns(2)

        with col1:
            st.subheader("General Training (Required)")
            for i, training in enumerate(general_training):
                st.checkbox(training, key=f"gen_train_{i}")

        with col2:
            st.subheader(f"{role}-Specific Training")
            role_courses = role_training.get(role, ["No specific training modules assigned yet."])
            for i, training in enumerate(role_courses):
                st.checkbox(training, key=f"role_train_{i}")

        st.markdown("---")

        # Footer
        st.success(f"✅ Onboarding package generated successfully for {employee_name}!")
        st.info("💡 **Next Steps:** Save this page, complete all checklists, and reach out to HR if you have any questions.")

        # Download button
        st.markdown("### 📥 Download Your Onboarding Package")

        # Create a text version for download
        download_content = f"""
AI-POWERED EMPLOYEE ONBOARDING SYSTEM
{'='*50}

EMPLOYEE INFORMATION
Employee Name: {employee_name}
Role: {role}
Department: {department}
Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

WELCOME EMAIL
{'='*50}
Subject: Welcome to the Team, {employee_name}!

Dear {employee_name},

Welcome to our company! We are thrilled to have you join us as a {role} in the {department} department.

Your first day is just around the corner, and we want to ensure you have a smooth and exciting start.

Best regards,
The {department} Team & HR Department

7-DAY ONBOARDING PLAN
{'='*50}
"""
        for day, tasks in onboarding_plans.items():
            download_content += f"\n{day}:\n"
            for task in tasks:
                download_content += f"  - {task}\n"

        download_content += f"\n\nREQUIRED DOCUMENTS CHECKLIST\n{'='*50}\n"
        for doc in required_docs:
            download_content += f"☐ {doc}\n"

        download_content += f"\n\nIT ACCESS CHECKLIST\n{'='*50}\n"
        download_content += "Base Access:\n"
        for access in base_access:
            download_content += f"☐ {access}\n"
        download_content += f"\n{department}-Specific Access:\n"
        for access in dept_access.get(department, []):
            download_content += f"☐ {access}\n"

        download_content += f"\n\nTRAINING RESOURCES\n{'='*50}\n"
        download_content += "General Training:\n"
        for training in general_training:
            download_content += f"☐ {training}\n"
        download_content += f"\n{role}-Specific Training:\n"
        for training in role_training.get(role, []):
            download_content += f"☐ {training}\n"

        st.download_button(
            label="Download as Text File",
            data=download_content,
            file_name=f"onboarding_{employee_name.replace(' ', '_')}.txt",
            mime="text/plain"
        )

# Sidebar with additional information
with st.sidebar:
    st.header("About")
    st.write("This AI-Powered Employee Onboarding System helps streamline the onboarding process by generating personalized onboarding packages.")

    st.markdown("---")

    st.header("Features")
    st.write("✅ Welcome email generation")
    st.write("✅ 7-day onboarding plan")
    st.write("✅ Document checklist")
    st.write("✅ IT access management")
    st.write("✅ Role-based training")
    st.write("✅ Download capability")

    st.markdown("---")

    st.header("Instructions")
    st.write("1. Enter employee details")
    st.write("2. Click 'Generate Onboarding Package'")
    st.write("3. Review all sections")
    st.write("4. Download the package")
    st.write("5. Share with the new employee")
