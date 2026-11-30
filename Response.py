import ollama

system_prompt = {
    "role": "system",
    "content": "You are a friendly AI assistant. Explain concepts simply."
}

history = [system_prompt.copy()]

def response(user):
    
    history.append({
        "role":"user",
        "content":user
    })
    
    try:
        stream = ollama.chat(
            model = "gemma3:latest",
            messages = history,
            stream = True
        )
        print("\nBot: ",end="",flush =True)
        
        bot_response = ""
        
        for chunk in stream:
            
            content = chunk["message"]["content"]
            print(content,end="",flush =True)
            bot_response += content
        
        print("\n")
        
        history.append(
            {
                "role":"assistant",
                "content":bot_response
            }
        )
        
    except Exception as e:
        print("Error: ",e)
        #remove the failed user message
        history.pop()