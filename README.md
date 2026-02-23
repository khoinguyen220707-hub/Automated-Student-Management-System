# Automated-Student-Management-System
A professional Python GUI application for academic record management and email reporting through SMTP integration
Developed by **Mai Nguyen**

## Key Features
* **Full GUI Experience:** Interactive interface built with Tkinter
* **Automated Reporting:** Integrated GMAIL SMTP system to send academic reports to parents
* **Data Analytics:** Built-in logic for grade classification and student ranking based on statistics

## Tech Stack
* **Language:** Python
* **UI Framework:** Tkinter
* **Automation:** SMTP (Gmail)
* **Storage:** Structured CSV

## Configuration Note:
For Data Integrity and security, the '.env' file containing the 'GMAIL_PASSWORD' for SMTP is excluded and secured in a private folder
To enable the Email Reporting feature:
1. Generate a Gmail app Password:
* Enable Two-Factor Authentication (2FA) on your Google Account
* Go to Security settings and generate a 16-character App Password
2. Set up the Environment Variables:
* Create a .env file in the root directory
* Add your credential: GMAIL_PASSWORD=your_16_character_code_here

## To run the project:
1. Clone this repository
2. Install the required dependency: pip install python-dotenv
3. Launch the Teacher Dashboard: Run python teacher_gui.py
4. Launch the Parent Portal: Run python parent_portal.py
