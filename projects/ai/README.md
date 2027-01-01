
# Study Buddy AI Assistant

## Project Description

Study Buddy AI Assistant is a Python-based AI project designed to help students with their studies. It uses the OpenAI API to explain topics, provide study tips, and generate practice questions.

## Technologies Used

- Python
- OpenAI API
- OpenAI Python Library
- Conditional Statements
- While Loop
- Exception Handling

## Project Structure

```text
study_buddy/
├── study_buddy.py
└── README.md
```

## Features

- Explains topics in simple English.
- Provides useful study tips.
- Generates practice questions.
- Interactive menu-based interface.
- Uses AI to generate responses.
- Handles API errors using exception handling.

## Installation

Install the required OpenAI Python library:

```bash
pip install openai
```

## API Key Setup

The project requires an OpenAI API key.

Set the API key as an environment variable.

For Windows PowerShell:

```powershell
$env:OPENAI_API_KEY="your_api_key"
```

Do not share or upload your API key to GitHub.

## How to Run

1. Install Python on your computer.
2. Install the OpenAI library.
3. Configure your API key.
4. Open the project folder in VS Code.
5. Run the following command:

```bash
python study_buddy.py
```

## Menu Options

1. Explain a Topic
2. Get Study Tips
3. Generate Practice Questions
4. Exit

## Sample Output

```text
================================
       STUDY BUDDY AI
================================

Welcome! Your personal study assistant.

1. Explain a Topic
2. Get Study Tips
3. Generate Practice Questions
4. Exit

Enter your choice: 1

Enter the topic: Python Variables

Study Buddy AI:
Python variables are names used to store data.
For example:

name = "Ravi"
age = 20

Here, name and age are variables.
```

*Note: Actual AI responses may vary depending on the topic and API response.*

## Learning Outcomes

- Learned how to connect Python with an AI API.
- Understood API authentication.
- Practiced loops and conditional statements.
- Learned exception handling.
- Understood how AI generates educational content.

## Responsible AI Usage

AI-generated explanations and questions should be reviewed for correctness before using them for learning.

The project developer should test different topics and verify the generated responses.

## Limitations

- Requires an internet connection.
- Requires a valid OpenAI API key.
- API usage may involve charges.
- AI-generated information may sometimes be incorrect.

## Conclusion

Study Buddy AI Assistant is an educational project that demonstrates how Python and AI APIs can be combined to create a useful study assistant for students.
