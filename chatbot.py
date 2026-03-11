import tkinter as tk

def send():
    user_input = entry.get()
    chat.insert(tk.END, "You: " + user_input + "\n")
    
    user_input = user_input.lower()

    if user_input == "hello":
        response = "Bot: Hello! How can I help you?"
    elif user_input == "how are you":
        response = "Bot: I am fine!"
    elif user_input == "what is your name":
        response = "Bot: I am a rule-based chatbot."
    elif user_input == "bye":
        response = "Bot: Goodbye!"
    else:
        response = "Bot: I don't understand."

    chat.insert(tk.END, response + "\n")
    entry.delete(0, tk.END)

# Create window
window = tk.Tk()
window.title("Chatbot")

chat = tk.Text(window, height=15, width=50)
chat.pack()

entry = tk.Entry(window, width=40)
entry.pack()

send_button = tk.Button(window, text="Send", command=send)
send_button.pack()

window.mainloop()