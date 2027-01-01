
from openai import OpenAI

# Create AI client
client = OpenAI()

print("================================")
print("       STUDY BUDDY AI")
print("================================")

print("Welcome! Your personal study assistant.")

while True:
    print("\n1. Explain a Topic")
    print("2. Get Study Tips")
    print("3. Generate Practice Questions")
    print("4. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":
        topic = input("Enter the topic: ")

        prompt = f"""
        Explain {topic} in simple English.
        Use easy words and give one example.
        """

    elif choice == "2":
        topic = input("Enter your subject: ")

        prompt = f"""
        Give 5 useful study tips for learning {topic}.
        """

    elif choice == "3":
        topic = input("Enter the topic: ")

        prompt = f"""
        Generate 5 practice questions about {topic}.
        Do not include answers.
        """

    elif choice == "4":
        print("Thank you for using Study Buddy AI!")
        break

    else:
        print("Invalid choice. Please try again.")
        continue

    try:
        response = client.responses.create(
            model="gpt-4.1-mini",
            input=prompt
        )

        print("\nStudy Buddy AI:")
        print(response.output_text)

    except Exception as error:
        print("Unable to get AI response.")
        print("Please check your API setup and connection.")
