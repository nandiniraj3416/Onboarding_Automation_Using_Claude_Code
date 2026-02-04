# AI-Powered Employee Onboarding System

A comprehensive Streamlit application that automates and streamlines the employee onboarding process by generating personalized onboarding packages.

## Features

- **Welcome Email Generation**: Automatically creates personalized welcome emails for new employees
- **7-Day Onboarding Plan**: Provides a structured daily plan for the first week
- **Required Documents Checklist**: Interactive checklist of all necessary documentation
- **IT Access Management**: Department-specific IT access requirements and setup
- **FAQs**: Comprehensive answers to common questions from new employees
- **Role-Based Training**: Customized training resources based on employee role
- **Download Capability**: Export onboarding package as a text file

## Requirements

- Python 3.7 or higher
- Streamlit

## Installation

1. Clone the repository:
```bash
git clone https://github.com/nandiniraj3416/Onboarding_Automation_Using_Claude_Code.git
cd Onboarding_Automation_Using_Claude_Code
```

2. Install the required dependencies:
```bash
pip install streamlit
```

## Usage

1. Run the Streamlit application:
```bash
streamlit run app.py
```

2. The application will open in your default web browser (typically at `http://localhost:8501`)

3. Enter the employee information:
   - Employee Name
   - Role (select from dropdown)
   - Department (select from dropdown)

4. Click "Generate Onboarding Package" to create a personalized onboarding plan

5. Review all sections and download the package as needed

## Supported Roles

- Software Engineer
- Product Manager
- Data Scientist
- Designer
- Marketing Manager
- Sales Representative
- HR Specialist
- Finance Analyst

## Supported Departments

- Engineering
- Product
- Data & Analytics
- Design
- Marketing
- Sales
- Human Resources
- Finance

## Application Structure

- `app.py`: Main Streamlit application containing all functionality
- `README.md`: Documentation and setup instructions

## How It Works

The application uses conditional logic to customize the onboarding experience based on:

1. **Department**: Determines specific IT access requirements and tools
2. **Role**: Customizes training resources and learning paths

Each generated package includes:
- Professional welcome email
- Structured 7-day onboarding timeline
- Complete documentation checklist
- IT access requirements (base + department-specific)
- Comprehensive FAQs
- Role-specific training modules

## Screenshots

The application features:
- Clean, intuitive interface
- Organized section headers
- Interactive checklists
- Expandable FAQ sections
- Download functionality
- Sidebar with instructions

## Contributing

Feel free to submit issues or pull requests to improve the application.

## License

This project is open source and available for educational and commercial use.