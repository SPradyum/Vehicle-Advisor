# main.py

import customtkinter as ctk
from ui import VehicleAdvisorUI

def main():
    ctk.set_appearance_mode("dark")
    ctk.set_default_color_theme("blue")

    app = ctk.CTk()
    app.title("Intelligent Vehicle Buying Advisor")
    app.geometry("1200x720")

    VehicleAdvisorUI(app)

    app.mainloop()

if __name__ == "__main__":
    main()
