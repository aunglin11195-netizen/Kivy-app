from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label

class MyApp(App):
    def build(self):
        layout = BoxLayout(orientation='vertical')

        label = Label(text="မင်္ဂလာပါ ရေရေ")
        button = Button(text="Click Me")

        def on_click(instance):
            label.text = "You Clicked!"

        button.bind(on_press=on_click)

        layout.add_widget(label)
        layout.add_widget(button)

        return layout

MyApp().run()
