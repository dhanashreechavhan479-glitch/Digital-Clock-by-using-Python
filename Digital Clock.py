import tkinter as tk
import time

# Create main window
root = tk.Tk()
root.title("Digital Clock")
root.geometry("500x200")
root.configure(bg="black")

# Create clock label
label = tk.Label(
    root,
    font=("Arial", 50),
    bg="black",
    fg="green"
)
label.pack(padx=20, pady=20)

# Function to update time
def update_time():
    label.config(text=time.strftime("%H:%M:%S"))
    label.after(1000, update_time)

# Call function
update_time()

# Run application
root.mainloop()