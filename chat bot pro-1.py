from datetime import datetime
import random
from rich.panel import Panel
from rich.console import Console
from rich.prompt import Prompt
def clean_input(user_input):
    return user_input.lower().strip()
console = Console()
######################################################
title = Panel(
    "WELCOME TO AI CHATBOT",
    subtitle="Powered By Nour",
    style="bold magenta",
    border_style="bright_blue"
)

console.print(title, justify="center")

# Greetings
greetings = [

    "Hello, I am a chatbot. How can I serve you today?",

    "Hi there! How can I help you today?",

    "Good day! What can I do for you?"
]

console.print(
    random.choice(greetings),
    style="bold cyan red"
)

help_box = Panel(

    "Type 'help' to see available options or 'bye' to exit the chat.",

    title="ALERT",

    border_style="yellow",

    style="bold yellow"
)
console.print(help_box, justify="right")

######################################################################
responses = {

    "what is your name?":
    "my name is chatbot.",

    "how are you?":
    "I am doing well, thank you for asking.",

    "what can you do?":
    "I can answer your questions.",

    "hi": [
        "Hello! How can I assist you today?",
        "Hi there! How is your day going?",
        "Greetings! What can I do for you?"
    ],

    "hello": [
        "Hey there",
        "Hello!",
        "Welcome back!",
        "Hello, how can I help you?"
    ],

    "who are you?":
    " I am an AI chatbot created by Nour.",


    "good": [
    "That's great to hear! How can I assist you today?",
    "wonderful! So how can I assist you today?",
    ]
}

#############################################################
while True:
    user_input = clean_input(
       Prompt.ask("[bold cyan]You[/bold cyan]")
    )
    user_input = user_input.replace(" ?", "?")#to remove space before question mark
    user_input = " ".join(user_input.split()) #to remove extra spaces
    user_input = user_input.replace("?", "")
    if user_input in ["bye", "goodbye", "exit"]:

        console.print(
            "Chatbot: Goodbye!",
            style="bold red"
        )
        break

    if user_input in ["help", "options"]:
        console.print(
            "Chatbot: You can ask me about my name, how I am doing, or just say hi!,time and date.",
            style="bold red"
        )
        continue

    if user_input in ["what day is it?","what is the date?","date"]:
        console.print(
            f"Chatbot: Today is {datetime.now().strftime('%Y-%m-%d')}.",
            style="bold yellow"
        )
        continue

    if user_input in ["time", "what time is it?", "current time"]:

        current_time = datetime.now().strftime("%H:%M:%S")

        console.print(
            f"Current Time: {current_time}",
            style="bold green"
        )
        continue

    response = responses.get(user_input)

    if response is None:
        response = responses.get(user_input + "?")

    if response is None:
        response = "I'm not sure how to respond to that."
    if isinstance(response, list):

        response = random.choice(response)

    console.print(
        f"Chatbot: {response}",
        style="bold green"
    )
    