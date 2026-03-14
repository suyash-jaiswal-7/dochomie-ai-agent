from agent.symptom_parser import parse_symptoms
from agent.triage_agent import analyze

print("\n🩺 Welcome to DocHomie")
print("----------------------")

user_input = input("\nEnter your symptoms: ")

symptoms = parse_symptoms(user_input)

print("\nAnalyzing...\n")

result = analyze(user_input)

print("\nDocHomie Analysis:\n")
print(result)