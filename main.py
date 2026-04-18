# This is just practice with Kivy. I will be creating an app that will add two numbers, specified by the user, together and display the result to the screen.

import kivy
from kivy.lang import Builder
from kivy.app import App
from kivy.uix.widget import Widget
from kivy.properties import ObjectProperty

Builder.load_file('mystyle.kv')
class GridClass(Widget):

    # Use the numbers specified in the mystyle.kv file.
    number1 = ObjectProperty(None)
    number2 = ObjectProperty(None)
    result = ObjectProperty(None)

    def press(self):
        # Have to convert them to int to add them correctly.
        # try, except for error handling.
        try:
            number1 = self.number1.text
            number2 = self.number2.text

            if number1 == '':
                number1 = 0
            
            if number2 == '':
                number2 = 0
            
            number1 = int(number1)
            number2 = int(number2)

            self.result.text = str(number1 + number2)
        
        except ValueError:
            # Show the error on screen if user enters anyting but an integer.
            self.result.text = 'Invalid input, must enter integer'

        # Clear the text input boxes
        self.number1.text = ''
        self.number2.text = ''


class NumberAdd(App):
    def build(self):
        return GridClass()
    
if __name__ == '__main__':
    NumberAdd().run()
