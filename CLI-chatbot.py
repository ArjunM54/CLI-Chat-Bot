import ollama
import json
import os
from Response import response ,history ,system_prompt


File_Name = "chat_history.json"
#saving history

def save_history():
    
    with open(File_Name,"w",encoding="utf8") as file:
        
        json.dump(
            history,
            file,
            indent=4
        )
    
    print("\n---History saved successfully!---")
    
def reset_history():
    
    history.clear()
    history.append(system_prompt.copy())
    print("\n---History reset successfully---")
    
def main():
    
    print("\n===================================")
    print("\n==== Welcome To My CLI Chatbot ====")
    print("\n===================================")
    
    print("\n 1./save for save history.")
    print(" 2./reset for reset history.")
    print(" 3.exit or bye to leave!")
    
    while True:
        user = input("\nYou: ")
        
        if not user:
            continue
        
        if user.lower() in ["exit","bye"]:
            print("\nBot: Goodbye have a Nice Day!")
            break
            
        elif user.lower() == "/save":
            save_history()
            
        elif user.lower() == "/reset":
            reset_history()
            
        else:
            response(user)
            
if __name__ == "__main__":
    main()