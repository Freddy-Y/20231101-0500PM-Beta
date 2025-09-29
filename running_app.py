from kivy.app import App
from kivy.lang.builder import Builder
from kivy.core.window import Window
from kivy.clock import Clock
from kivy.clock import partial
from kivy.properties import ListProperty
from kivy.properties import StringProperty
from kivy.properties import BooleanProperty

from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.behaviors import ButtonBehavior
from kivy.uix.image import Image
from kivy.uix.screenmanager import ScreenManager
from kivy.uix.screenmanager import Screen
from kivy.uix.screenmanager import WipeTransition
from kivy.uix.widget import Widget

from kivy.graphics import RoundedRectangle
from kivy.graphics import Ellipse

import logging

import conditions_calculator
import running_tracker

# Setting up logger

logger = logging.getLogger("my_logger")
logger.handlers = []
logger.setLevel(logging.DEBUG)
file_handler = logging.FileHandler("log_data.log")
logger.addHandler(file_handler)
formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')
file_handler.setFormatter(formatter)

with open("log_data.log", 'a') as f:
    f.write('\n')


# Custom widgets

class ConditionsLabel(Label):
    def get_running_index(self):
        self.running_index = conditions_calculator.calculate_running_index()
        return self.running_index
    
    def get_weather(self):
        self.weather = conditions_calculator.calculate_weather()
        return self.weather
    
    def get_weather_description(self):
        self.weather = conditions_calculator.calculate_weather()
        final_string = ""
        for word in self.weather.split("-"):
            final_string += word.capitalize()
            if len(final_string) != len(self.weather):
                final_string += " "
        return final_string


class ConditionsImage(Image):
    def get_weather_image(self):
        self.weather = conditions_calculator.calculate_weather()
        return "app_images/Weather_Icons/" + self.weather + ".png"
    

class RunLabel(Label):
    elapsed_time = StringProperty("")
    traveled_distance = StringProperty("")
    speed = StringProperty("")
    summary = StringProperty("")
    
    def reset_run(self):
        running_tracker.reset_run()

    def get_elapsed_time(self, dt = 0):
        self.elapsed_time = str(running_tracker.formatted_elapsed_time)
        # print(f"IN RUNLABEL, THE ELAPSED TIME IS: {self.elapsed_time}")
        self.text = self.elapsed_time
    
    def get_traveled_distance(self, dt = 0):
        self.traveled_distance = str(running_tracker.formatted_traveled_distance)
        self.text = self.traveled_distance
    
    def get_speed(self, dt = 0):
        self.speed = str(running_tracker.formatted_speed)
        self.text = self.speed

    def get_summary(self):
        return "10/31/2023\n00:31.26\n0.06 miles\n4.78 mph"


class RunLabelWithoutOutline(Label):
    elapsed_time = StringProperty("")
    traveled_distance = StringProperty("")
    speed = StringProperty("")
    
    def reset_run(self):
        running_tracker.reset_run()

    def get_elapsed_time(self, dt = 0):
        self.elapsed_time = str(running_tracker.formatted_elapsed_time)
        # print(f"IN RUNLABEL, THE ELAPSED TIME IS: {self.elapsed_time}")
        self.text = self.elapsed_time
    
    def get_traveled_distance(self, dt = 0):
        self.traveled_distance = str(running_tracker.formatted_traveled_distance)
        self.text = self.traveled_distance
    
    def get_speed(self, dt = 0):
        self.speed = str(running_tracker.formatted_speed)
        self.text = self.speed

class RectangularRunButton(Button):
    def start_pause_run(self):
        running_tracker.start_pause_run()
    
    def stop_run(self):
        running_tracker.stop_run()

    def get_run_status(self):
        run_status = BooleanProperty(True)
        run_status = running_tracker.run_in_progress
        return run_status
    
    def update_button_image(self):
        if self.get_run_status():
            self.background_normal = "app_images/pause_icon.png"
        else:
            self.background_normal = "app_images/start_icon.png"

class RoundRunButton(Button):
    radius = ListProperty([100, 100, 100, 100])

    def __init__(self, **kwargs):
        super(Button, self).__init__(**kwargs)
        Clock.schedule_once(self.update_radius, -1)

    def update_radius(self, *args):
        min_dimension = min(self.parent.width, self.parent.height)
        radius = min_dimension / 2

        # Update the radius in kv file
        self.radius = [radius] * 4
        return self.radius
    
    def start_run(self):
        running_tracker.start_pause_run()
    
    def stop_run(self):
        running_tracker.save_data()
        running_tracker.stop_run()


class AestheticButton(Button):
    pass

class Widget(Widget):
    # This path is the path to the "Congressional App Project" folder, which prevents having to type really long paths
    # Will also make it easier to run on other devices which may not have this folder in the same exact file location

    directory_location = r"Internal storage\Documents\Pydroid3\20231015 0655PM congressional-app"       # FOR ANDROID
    # directory_location = r"C:\Users\fredd\COMPSCI\Congressional App Project\Resources\"               # FOR WINDOWS


# Custom classes

class LoginScreen(Screen):
    pass

class HomeScreen(Screen):
    pass

class PastRunsScreen(Screen):
    pass

class RunScreen(Screen):
    pass

class RunCompletedScreen(Screen):
    pass

class Running_App(App):
    elapsed_time_run_label = RunLabel(text = "Initial Text")
    traveled_distance_run_label = RunLabel(text = "Initial Text")
    speed_run_label = RunLabel(text = "Initial Text")

    def build(self):
        # Window.size = (350, 610)
        Clock.schedule_interval(running_tracker.update_time, running_tracker.max_time_increment)
        Clock.schedule_interval(partial(self.elapsed_time_run_label.get_elapsed_time), running_tracker.max_time_increment)

        Clock.schedule_interval(running_tracker.update_distance, running_tracker.max_time_increment)
        Clock.schedule_interval(partial(self.traveled_distance_run_label.get_traveled_distance), running_tracker.max_time_increment)

        Clock.schedule_interval(running_tracker.update_speed, running_tracker.max_time_increment)
        Clock.schedule_interval(partial(self.speed_run_label.get_speed), running_tracker.max_time_increment)


if __name__ == "__main__":
    Running_App().run()
