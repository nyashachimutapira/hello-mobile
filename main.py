""" 
Hello Mobile App - Kivy
------------------------
Author: Your Name
Date: 2025-11-13

A simple mobile app that takes user input and displays a personalized message.
"""

from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.properties import StringProperty
from kivy.lang import Builder

Builder.load_file("hello.kv")

class HelloScreen(BoxLayout):
    message = StringProperty("Welcome to Hello Mobile!")

    def greet_user(self):
        name = self.ids.name_input.text.strip()
        if name:
            self.message = f"Hello, {name}! 👋"
        else:
            self.message = "Please enter your name first."

class HelloApp(App):
    def build(self):
        return HelloScreen()

if __name__ == "__main__":
    HelloApp().run()
