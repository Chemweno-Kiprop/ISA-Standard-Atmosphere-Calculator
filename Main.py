#Temperature decrease linearly as altitude increases
# T=T0 - L * h

#Pressure decreases exponentially as altitude increases
# P=P0 * (1 - (L * h) / T0)^(g

#density decreases exponentially as altitude increases calculated using the ideal gas law
# ρ=P / (R * T)

#where:
# T0 = sea level standard temperature = 288.15 K
# P0 = sea level standard pressure = 101325 Pa
# L = temperature lapse rate = 0.0065 K/m
# h = altitude in meters
# g = acceleration due to gravity = 9.80665 m/s²
# R = specific gas constant for dry air = 287.05 J/(kg·K)

import tkinter as tk
from tkinter import messagebox, ttk
import math

def calculate_atmospheric_properties(altitude):
    g=9.80665  # m/s²
    R=287.05   # J/(kg·K)
    T0=288.15  # K
    P0=101325  # Pa
    L=0.0065   # K/m

    if altitude > 12000:
        return None, "Altitude exceeds 12,000 meters limit for this model."
    if altitude < 0:
        return None, "We cannot calculate for altitudes below sealevel."
    
    #calculate temperature, pressure, and density
    temperature = T0 - (L * altitude)
    pressure = P0 * (1 - (L * altitude) / T0) ** (g / (R * L))
    density = pressure / (R * temperature)
    
    return (temperature, pressure, density), None

def on_calculate():
    try:
        #get input from user
        altitude = float(altitude_entry.get())

        #run calculations
        results, error= calculate_atmospheric_properties(altitude)

        if error:
            messagebox.showerror("Error", error)
        else:
            tempValue, presValue, densValue = results
            
            temp.set(f"{tempValue:.2f} K ({tempValue - 273.15:.2f} °C)")
            pres.set(f"{presValue:.2f} Pa ({presValue / 1000:.2f} kPa)")
            dens.set(f"{densValue:.3f} kg/m³")

    except ValueError:
        messagebox.showerror("Input Error", "Please enter a valid number for altitude.")

#setup GUI
root = tk.Tk()
root.title("Atmospheric Properties Calculator")
root.geometry("400x300")

#styling theme
style = ttk.Style(root)
style.theme_use('clam')

#title label
title_label = ttk.Label(root, text="Atmospheric Properties Calculator", font=("Helvetica",16))
title_label.pack(pady=10)

#input frame
input_frame = ttk.Frame(root)
input_frame.pack(pady=10)

altitude_label = ttk.Label(input_frame, text="Enter Altitude (m):")
altitude_label.grid(row=0, column=0, padx=5, pady=5)

altitude_entry = ttk.Entry(input_frame)
altitude_entry.grid(row=0, column=1, padx=5, pady=5)

#calculate button
calculate_button = ttk.Button(root, text="Calculate", command=on_calculate)
calculate_button.pack(pady=10)

#results frame
results_frame = ttk.Frame(root)
results_frame.pack(pady=10)

#stringVAR for results
temp = tk.StringVar()
pres = tk.StringVar()
dens = tk.StringVar()

#create rows for temperature, pressure, and density
def create_result_row(label_text, var, row):
    label = ttk.Label(results_frame, text=label_text)
    label.grid(row=row, column=0, padx=5, pady=5, sticky='e')
    result_label = ttk.Label(results_frame, textvariable=var)
    result_label.grid(row=row, column=1, padx=5, pady=5, sticky='w')
create_result_row("Temperature:", temp, 0)
create_result_row("Pressure:", pres, 1)
create_result_row("Density:", dens, 2)

#start GUI loop
root.mainloop()