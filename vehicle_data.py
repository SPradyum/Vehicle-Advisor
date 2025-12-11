# vehicle_data.py

# ============================
# VEHICLE DATASET (Cars + Bikes)
# ============================

vehicles = {

    # ----------------------------
    # Hatchbacks
    # ----------------------------
    "Maruti Alto K10": {
        "category": "Car",
        "body_type": "Hatchback",
        "fuel_type": ["Petrol"],
        "price_min": 3.8,
        "price_max": 5.8,
        "mileage": 22,
        "maintenance": 7000,
        "power": 2,
        "comfort": 2,
        "safety": 2
    },

    "Maruti Swift": {
        "category": "Car",
        "body_type": "Hatchback",
        "fuel_type": ["Petrol", "CNG"],
        "price_min": 6.0,
        "price_max": 9.5,
        "mileage": 21,
        "maintenance": 8000,
        "power": 3,
        "comfort": 3,
        "safety": 3
    },

    "Hyundai i20": {
        "category": "Car",
        "body_type": "Hatchback",
        "fuel_type": ["Petrol"],
        "price_min": 7.0,
        "price_max": 11.0,
        "mileage": 18,
        "maintenance": 9000,
        "power": 3,
        "comfort": 4,
        "safety": 4
    },

    "Tata Altroz": {
        "category": "Car",
        "body_type": "Hatchback",
        "fuel_type": ["Petrol", "Diesel"],
        "price_min": 7.0,
        "price_max": 10.5,
        "mileage": 19,
        "maintenance": 8500,
        "power": 3,
        "comfort": 4,
        "safety": 5
    },

    # ----------------------------
    # Compact SUVs
    # ----------------------------
    "Tata Punch": {
        "category": "Car",
        "body_type": "SUV",
        "fuel_type": ["Petrol"],
        "price_min": 6.0,
        "price_max": 10.0,
        "mileage": 18,
        "maintenance": 9000,
        "power": 3,
        "comfort": 3,
        "safety": 5
    },

    "Hyundai Venue": {
        "category": "Car",
        "body_type": "SUV",
        "fuel_type": ["Petrol", "Diesel"],
        "price_min": 7.7,
        "price_max": 13.0,
        "mileage": 17,
        "maintenance": 12000,
        "power": 4,
        "comfort": 4,
        "safety": 4
    },

    "Kia Sonet": {
        "category": "Car",
        "body_type": "SUV",
        "fuel_type": ["Petrol", "Diesel"],
        "price_min": 7.8,
        "price_max": 14.0,
        "mileage": 18,
        "maintenance": 12000,
        "power": 4,
        "comfort": 4,
        "safety": 4
    },

    "Mahindra XUV300": {
        "category": "Car",
        "body_type": "SUV",
        "fuel_type": ["Petrol", "Diesel"],
        "price_min": 8.4,
        "price_max": 14.0,
        "mileage": 17,
        "maintenance": 14000,
        "power": 4,
        "comfort": 4,
        "safety": 5
    },

    # ----------------------------
    # Mid-size SUVs
    # ----------------------------
    "Hyundai Creta": {
        "category": "Car",
        "body_type": "SUV",
        "fuel_type": ["Petrol", "Diesel"],
        "price_min": 12.0,
        "price_max": 20.0,
        "mileage": 16,
        "maintenance": 15000,
        "power": 4,
        "comfort": 5,
        "safety": 4
    },

    "Kia Seltos": {
        "category": "Car",
        "body_type": "SUV",
        "fuel_type": ["Petrol", "Diesel"],
        "price_min": 12.0,
        "price_max": 20.0,
        "mileage": 16,
        "maintenance": 15000,
        "power": 4,
        "comfort": 5,
        "safety": 4
    },

    # ----------------------------
    # MAHINDRA FULL LIST
    # ----------------------------
    "Mahindra Thar": {
        "category": "Car",
        "body_type": "SUV",
        "fuel_type": ["Petrol", "Diesel"],
        "price_min": 11.5,
        "price_max": 17.0,
        "mileage": 12,
        "maintenance": 18000,
        "power": 5,
        "comfort": 3,
        "safety": 5
    },

    "Mahindra Scorpio-N": {
        "category": "Car",
        "body_type": "SUV",
        "fuel_type": ["Diesel"],
        "price_min": 13.0,
        "price_max": 24.0,
        "mileage": 15,
        "maintenance": 18000,
        "power": 5,
        "comfort": 4,
        "safety": 5
    },

    "Mahindra XUV700": {
        "category": "Car",
        "body_type": "SUV",
        "fuel_type": ["Petrol", "Diesel"],
        "price_min": 14.0,
        "price_max": 26.0,
        "mileage": 14,
        "maintenance": 20000,
        "power": 5,
        "comfort": 5,
        "safety": 5
    },

    "Mahindra Bolero": {
        "category": "Car",
        "body_type": "SUV",
        "fuel_type": ["Diesel"],
        "price_min": 9.8,
        "price_max": 12.0,
        "mileage": 16,
        "maintenance": 11000,
        "power": 3,
        "comfort": 2,
        "safety": 3
    },

    # ----------------------------
    # Electric Cars
    # ----------------------------
    "Tata Nexon EV": {
        "category": "Car",
        "body_type": "SUV",
        "fuel_type": ["EV"],
        "price_min": 14.5,
        "price_max": 19.0,
        "mileage": 0,
        "maintenance": 5000,
        "power": 4,
        "comfort": 5,
        "safety": 5
    },

    "MG ZS EV": {
        "category": "Car",
        "body_type": "SUV",
        "fuel_type": ["EV"],
        "price_min": 22.0,
        "price_max": 28.0,
        "mileage": 0,
        "maintenance": 6000,
        "power": 5,
        "comfort": 5,
        "safety": 5
    },

    # ----------------------------
    # Bikes — Commuter + Sports
    # ----------------------------
    "Hero Splendor Plus": {
        "category": "Bike",
        "fuel_type": ["Petrol"],
        "price_min": 0.75,
        "price_max": 0.90,
        "mileage": 65,
        "maintenance": 2500,
        "power": 1,
        "comfort": 2
    },

    "Bajaj Pulsar 150": {
        "category": "Bike",
        "fuel_type": ["Petrol"],
        "price_min": 1.1,
        "price_max": 1.4,
        "mileage": 45,
        "maintenance": 3500,
        "power": 3,
        "comfort": 3
    },

    "Yamaha R15 V4": {
        "category": "Bike",
        "fuel_type": ["Petrol"],
        "price_min": 1.8,
        "price_max": 2.1,
        "mileage": 40,
        "maintenance": 5000,
        "power": 4,
        "comfort": 3
    },

    "Royal Enfield Classic 350": {
        "category": "Bike",
        "fuel_type": ["Petrol"],
        "price_min": 1.9,
        "price_max": 2.4,
        "mileage": 35,
        "maintenance": 6000,
        "power": 3,
        "comfort": 4
    },

    "Ather 450X": {
        "category": "Bike",
        "fuel_type": ["EV"],
        "price_min": 1.4,
        "price_max": 1.6,
        "mileage": 0,
        "maintenance": 1000,
        "power": 3,
        "comfort": 4
    }
}
