User Information Form with Validation
This project is a simple Streamlit web application that collects user information and validates each input using regular expressions (regex).
It ensures that users enter their details in the correct format before submission.
🚀 Features
•	User-friendly web form built with Streamlit
•	Real-time validation for:
o	Name (alphabets only)
o	Date of Birth (mm-dd-yyyy)
o	Email address
o	Mobile number (10 digits)
o	Aadhar number (12 digits)
o	Experience (single digit)
•	Clear success, error, and warning messages
•	Clean and easy-to-understand code structure
________________________________________
📝 Technologies Used
•	Python
•	Streamlit
•	Regular Expressions (re module)
________________________________________
📦 Installation
1.	Clone this repository:
git clone https://github.com/yourusername/your-repo-name.git
cd your-repo-name
2.	Install required packages:
pip install streamlit
3.	Run the Streamlit app:
streamlit run regex.py
________________________________________

🧠 How It Works
The application uses a helper function:
def validate_input(pattern, text):
    return re.fullmatch(pattern, text)
Each input field is validated using a specific regex to ensure data accuracy.
On clicking Submit, the app:
•	Checks all fields
•	Displays validated information if all fields are correct
•	Shows detailed warnings for incorrectly formatted fields
________________________________________
📂 Project Structure
📁 project-folder
 └── user_form_app.py         # Main Streamlit application script
 └── README.md                # Documentation file
________________________________________
📸 Demo
You can add a screenshot here:
![App Screenshot](path-to-image)
________________________________________
🤝 Contributing
Feel free to submit issues or pull requests to improve the project.
________________________________________
📜 License
This project is open-source and available under the MIT License.
________________________________________

