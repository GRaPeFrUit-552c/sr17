import tkinter as tk

# Dictionary

items = {

    "giant bouncy ball": 23,

    " BIG Banana boat": 101,

    "gliding plane toy": 12,

    "Realistic robot dog": 300,

    "10000 inch plasma tv": 5500,

    "teddy bear": 5

}

# Create the main window

root = tk.Tk()

root.title(" Tommy's Toy Tick Tock Clock Shop")

root.geometry("400x400")  # Set the window size

# Create a frame for the food selection

frame = tk.Frame(root, padx=10, pady=10)

frame.pack(fill="both", expand=True)


# Create Checkbuttons for food items

toy_vars = {}  # Dictionary to store the state of each Checkbutton

for i, (toy, prices) in enumerate(items.items()):

    var = tk.IntVar()  # Variable to track the state of the Checkbutton

    chk = tk.Checkbutton(frame, text=f"{toy} (${prices:.2f})", variable=var)

    chk.grid(row=i, column=0, sticky='w', padx=10, pady=5)  # Place the Checkbutton in the grid

    toy_vars[toy] = var  # Store the variable in the dictionary


# Function to calculate total calories

def calculate_prices():

    total_prices = 0
 
    for toy, var in toy_vars.items():

        if var.get() == 1:

            total_prices += items[toy]
 
    # Feedback logic (INSIDE function)

    if total_prices < 510:

        feedback = "Great choice! price is within budget."


 
    # Display result

    result_label.config(

        text=f"Total: {total_prices}\n{feedback}"

    )
 
# Add Calculate button

calculate_button = tk.Button(frame, text="Calculate", command=calculate_prices)

calculate_button.grid(row=len(items), column=0, pady=10)

# Label to display results

result_label = tk.Label(frame, text="", font=("Arial", 12))

result_label.grid(row=len(items) + 1, column=0, pady=10)

# Run the application

root.mainloop()


 





