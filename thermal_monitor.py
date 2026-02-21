import random # Load tool for random numbers
import time # Load tool for time pauses
from datetime import datetime # Load tool for date and time

# --- CONFIGURATION ---
Max_Temp = 80 # Stores the maximum temperature
Min_Temp = 60 # Stores the minimum temperature
Log_Datei = "machine_Log2.txt" # Name of the log file

# Professional color codes for the terminal (VS Code output)
RED = "\033[91m" # Set color to Red
BLUE = "\033[94m" # Set color to Blue
GREEN = "\033[92m" # Set color to Green
YELLOW = "\033[93m" # Set color to Yellow
BOLD = "\033[1m" # Bold text
END = "\033[0m" # Reset color to default

# Display start message to the user
print(f"{YELLOW}---- Waiting for synchronization (next 10s mark) ----{END}")

# --- SYNCHRONIZATION (Countdown) ---
while True: # Loop until the start time is reached
    second = datetime.now().second # Get current second
    rest = (10 - (second % 10)) % 10 # Calculate seconds until next 10s mark
    
    if rest == 0: # If we are exactly at a 10s mark
        print("\r" + " " * 55, end="\r") # Clear the line to remove "1 seconds"
        print(f"{YELLOW}{BOLD}---- START! ----{END}") # Final start signal
        break # Exit the wait loop
    
    # Display countdown and overwrite the line
    print(f"{YELLOW}Waiting for clean start... {rest} seconds remaining   {END}", end="\r", flush=True)
    time.sleep(0.1) # Wait a tenth of a second

# --- SECOND SAFETY CHECK ---
while True: # Brief loop for fine-tuning
    now_second = datetime.now().second # Check second again
    if now_second % 10 == 0: # Check if it fits exactly
        break # Final execution start
    time.sleep(0.1) # Wait briefly

# --- MAIN MONITORING LOOP ---
while True: # Main loop for measurements
    current_temp = random.randint(50, 99) # Generate a random temperature
    timestamp = datetime.now().strftime("%d.%m.%Y %H:%M:%S") # Format timestamp

    # --- CASE 1: TOO HOT ---
    if current_temp > Max_Temp: # If temperature is too high
        symbol = "▲" # Warning symbol Up
        tag = "[   HIGH ]" # Status tag
        color = RED # Set color to Red
        status_text = f"[{timestamp}] {tag} {symbol} | ALARM! Too Hot:     {current_temp}°C" # Assemble text
        
        print(f"{color}{status_text}{END}") # Output in color to terminal
        with open(Log_Datei, "a", encoding="utf-8") as file: # Open log file
            file.write(status_text + "\n") # Save alarm line

    # --- CASE 2: TOO COLD ---
    elif current_temp < Min_Temp: # If temperature is too low
        symbol = "▼" # Warning symbol Down
        tag = "[   LOW  ]" # Status tag
        color = BLUE # Set color to Blue
        status_text = f"[{timestamp}] {tag} {symbol} | WARNING! Too Cold:  {current_temp}°C" # Assemble text
        
        print(f"{color}{status_text}{END}") # Output in color to terminal
        with open(Log_Datei, "a", encoding="utf-8") as file: # Open log file
            file.write(status_text + "\n") # Save warning line

    # --- CASE 3: STATUS OK ---
    else: # If temperature is within normal range
        symbol = "█" # Stable block symbol
        tag = "[   MID  ]" # Status tag
        color = GREEN # Set color to Green
        status_text = f"[{timestamp}] {tag} {symbol} | Status Normal:      {current_temp}°C" # Assemble text
        
        print(f"{color}{status_text}{END}") # Output in color to terminal
        
        # Save line to file even during normal state
        with open(Log_Datei, "a", encoding="utf-8") as file: # Open log file
            file.write(status_text + "\n") # Save status line

    # Wait 2 seconds until the next measurement
    time.sleep(2)