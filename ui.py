# ui.py

import customtkinter as ctk
from tkinter import messagebox
from advisor_engine import recommend_top_n
from vehicle_data import vehicles
from utils import format_lakhs

# ----------------------------
# THEME COLORS
# ----------------------------
ACCENT = "#00aaff"
BG = "#0d1117"
CARD = "#161b22"
TEXT = "#e6e6e6"
HEADER = "#00c8ff"
ROW_ALT = "#1f2630"


class VehicleAdvisorUI(ctk.CTkFrame):
    def __init__(self, parent):
        super().__init__(parent, fg_color=BG)
        self.parent = parent
        self.pack(fill="both", expand=True)
        self.build_layout()

    # ------------------------------------------------------
    # MAIN LAYOUT (Split into Preferences panel + Results)
    # ------------------------------------------------------
    def build_layout(self):
        title = ctk.CTkLabel(
            self,
            text="🚗 Intelligent Vehicle Buying Advisor",
            font=("Segoe UI", 28, "bold"),
            text_color=ACCENT
        )
        title.pack(pady=(12, 18))

        container = ctk.CTkFrame(self, fg_color=BG)
        container.pack(fill="both", expand=True)

        container.grid_columnconfigure(0, weight=1)
        container.grid_columnconfigure(1, weight=2)
        container.grid_rowconfigure(0, weight=1)

        # LEFT PANEL
        pref_frame = ctk.CTkFrame(container, fg_color=CARD, corner_radius=15)
        pref_frame.grid(row=0, column=0, sticky="nsew", padx=12, pady=12)

        # RIGHT PANEL
        result_frame = ctk.CTkFrame(container, fg_color=CARD, corner_radius=15)
        result_frame.grid(row=0, column=1, sticky="nsew", padx=12, pady=12)

        self.build_preferences(pref_frame)
        self.build_results(result_frame)

    # ------------------------------------------------------
    # PREFERENCES PANEL
    # ------------------------------------------------------
    def build_preferences(self, frame):
        ctk.CTkLabel(
            frame,
            text="Preferences",
            font=("Segoe UI", 20, "bold"),
            text_color=ACCENT
        ).pack(anchor="w", padx=14, pady=(14, 8))

        # Budget
        bf = ctk.CTkFrame(frame, fg_color=CARD)
        bf.pack(fill="x", padx=14, pady=6)
        ctk.CTkLabel(bf, text="Budget (Lakhs):", text_color=TEXT).grid(row=0, column=0, sticky="w")
        self.b_min = ctk.CTkEntry(bf, placeholder_text="Min")
        self.b_max = ctk.CTkEntry(bf, placeholder_text="Max")
        self.b_min.grid(row=0, column=1, padx=6)
        self.b_max.grid(row=0, column=2, padx=6)

        # Daily running
        rf = ctk.CTkFrame(frame, fg_color=CARD)
        rf.pack(fill="x", padx=14, pady=6)
        ctk.CTkLabel(rf, text="Daily Running (km):", text_color=TEXT).grid(row=0, column=0, sticky="w")
        self.daily_km = ctk.CTkEntry(rf, placeholder_text="e.g., 40")
        self.daily_km.grid(row=0, column=1, padx=6)

        # Usage
        ctk.CTkLabel(frame, text="Usage Type:", text_color=TEXT).pack(anchor="w", padx=14, pady=(8, 0))
        self.usage_type = ctk.CTkOptionMenu(frame, values=["City", "Highway", "Mixed"])
        self.usage_type.pack(fill="x", padx=14, pady=6)

        # Fuel
        ctk.CTkLabel(frame, text="Preferred Fuel (comma separated / Any):", text_color=TEXT)\
            .pack(anchor="w", padx=14, pady=(8, 0))
        self.fuel_pref_entry = ctk.CTkEntry(frame, placeholder_text="Petrol, EV, Diesel, CNG, Any")
        self.fuel_pref_entry.pack(fill="x", padx=14, pady=6)

        # Body
        ctk.CTkLabel(frame, text="Preferred Body Type (comma separated / Any):", text_color=TEXT)\
            .pack(anchor="w", padx=14, pady=(8, 0))
        self.body_pref_entry = ctk.CTkEntry(frame, placeholder_text="SUV, Hatchback, Sedan, Bike, Any")
        self.body_pref_entry.pack(fill="x", padx=14, pady=6)

        # Priority
        ctk.CTkLabel(frame, text="Priority:", text_color=TEXT).pack(anchor="w", padx=14, pady=(8, 0))
        self.priority = ctk.CTkOptionMenu(frame, values=["Mileage", "Comfort", "Power", "Low Maintenance"])
        self.priority.pack(fill="x", padx=14, pady=6)

        # Button
        search_btn = ctk.CTkButton(
            frame,
            text="🔍 Find Best Vehicles",
            fg_color=ACCENT,
            hover_color="#0090cc",
            font=("Segoe UI", 16, "bold"),
            corner_radius=12,
            command=self.run_recommendations
        )
        search_btn.pack(fill="x", padx=14, pady=18)

    # ------------------------------------------------------
    # RESULTS PANEL
    # ------------------------------------------------------
    def build_results(self, frame):
        ctk.CTkLabel(
            frame,
            text="Top Recommendations",
            font=("Segoe UI", 20, "bold"),
            text_color=ACCENT
        ).pack(anchor="w", padx=14, pady=(14, 8))

        self.results_box = ctk.CTkTextbox(
            frame,
            height=540,
            fg_color=BG,
            text_color=TEXT,
            font=("Consolas", 13)
        )
        self.results_box.pack(fill="both", expand=True, padx=14, pady=14)

        self.results_box.insert("end", "Enter preferences and click Find Best Vehicles…\n")
        self.results_box.configure(state="disabled")

    # ------------------------------------------------------
    # RECOMMENDATION ENGINE EXECUTION
    # ------------------------------------------------------
    def run_recommendations(self):
        # Validate numeric input
        try:
            bmin = float(self.b_min.get())
            bmax = float(self.b_max.get())
            daily_km = float(self.daily_km.get())
        except:
            messagebox.showerror("Invalid Input", "Budget and Daily KM must be numbers.")
            return

        usage = self.usage_type.get()

        # Fuel pref
        fuel_raw = self.fuel_pref_entry.get().strip()
        fuel_pref = [] if fuel_raw.lower() == "any" or fuel_raw == "" else [f.strip().title() for f in fuel_raw.split(",")]

        # Body pref
        body_raw = self.body_pref_entry.get().strip()
        body_pref = [] if body_raw.lower() == "any" or body_raw == "" else [b.strip().title() for b in body_raw.split(",")]

        priority = self.priority.get()

        prefs = {
            "budget_min": bmin,
            "budget_max": bmax,
            "daily_km": daily_km,
            "usage_type": usage,
            "fuel_pref": fuel_pref,
            "body_pref": body_pref,
            "priority": priority,
        }

        # Fetch recommendations
        results = recommend_top_n(vehicles, prefs, n=12)

        self.results_box.configure(state="normal")
        self.results_box.delete("0.0", "end")

        if not results:
            self.results_box.insert("end", "No matching vehicles found. Try adjusting your preferences.\n")
            self.results_box.configure(state="disabled")
            return

        # -----------------------------
        # TABLE HEADER WITH COLORS
        # -----------------------------
        header = (
            f"{'Rank':<6}| {'Vehicle Name':<26}| {'Score %':<9}| "
            f"{'Price(L)':<12}| {'Fuel':<14}| {'Body':<12}| {'5 Year Cost(L)':<10}\n"
        )

        self.results_box.insert("end", header, "bold")
        self.results_box.insert("end", "-" * 100 + "\n")

        # -----------------------------
        # TABLE ROWS WITH SEPARATORS
        # -----------------------------
        rank = 1
        for r in results:
            v = vehicles[r["vehicle_name"]]
            cost = r["cost_estimate"]

            row = (
                f"{rank:<6}| "
                f"{r['vehicle_name']:<26}| "
                f"{(str(r['score']) + '%'):<9}| "
                f"{(str(v['price_min']) + '-' + str(v['price_max'])):<12}| "
                f"{(', '.join(v['fuel_type'])):<14}| "
                f"{v.get('body_type') if v.get('body_type') else v.get('category'):<12}| "
                f"{str(round(cost['total_cost_lakhs'], 2)):<10}\n"
            )

            # Alternate row shading simulation
            if rank % 2 == 0:
                self.results_box.insert("end", row, "alt")
            else:
                self.results_box.insert("end", row)

            rank += 1

        self.results_box.tag_config("alt", background=ROW_ALT, foreground=TEXT)
        self.results_box.configure(state="disabled")
