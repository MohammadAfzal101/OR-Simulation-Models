import tkinter as tk
from tkinter import ttk, scrolledtext
import random

def problem_1_dice_simulation(num_trials=100000):
    output = []
    output.append("--- Problem 1: Dice-Throwing Experiment ---")
    
    count_sum_7 = 0
    for _ in range(num_trials):
        dice1 = random.randint(1, 6)
        dice2 = random.randint(1, 6)
        if (dice1 + dice2) == 7:
            count_sum_7 += 1
            
    prob_estimated = count_sum_7 / num_trials
    prob_theoretical = 1 / 6
    
    output.append(f"Number of simulated trials: {num_trials}")
    output.append(f"Estimated Probability of sum = 7: {prob_estimated:.4f}")
    output.append(f"Theoretical Probability of sum = 7: {prob_theoretical:.4f}")
    output.append(f"Margin of Error: {abs(prob_estimated - prob_theoretical):.4f}\n")
    return "\n".join(output)

def problem_2_and_4_queueing_simulation(arrival_rate=3, service_rate=4, num_customers=50000):
    output = []
    output.append("--- Problem 2 & 4: Single-Server Queue (M/M/1) Simulation ---")
    
    inter_arrival_times = [random.expovariate(arrival_rate) for _ in range(num_customers)]
    service_times = [random.expovariate(service_rate) for _ in range(num_customers)]
    
    arrival_times = []
    current_time = 0
    for t in inter_arrival_times:
        current_time += t
        arrival_times.append(current_time)
        
    start_service_times = []
    finish_service_times = []
    waiting_times = []
    
    for i in range(num_customers):
        if i == 0:
            start = arrival_times[i]
        else:
            start = max(arrival_times[i], finish_service_times[i-1])
            
        start_service_times.append(start)
        wait = start - arrival_times[i]
        waiting_times.append(wait)
        
        finish = start + service_times[i]
        finish_service_times.append(finish)
        
    avg_waiting_time_sim = sum(waiting_times) / num_customers
    
    output.append("Problem 2: Estimated Average Waiting Time")
    output.append(f"Simulated Average Waiting Time (Wq) for {num_customers} customers: {avg_waiting_time_sim:.4f} time units\n")
    
    output.append("Problem 4: Compare analytical vs simulation results")
    rho = arrival_rate / service_rate
    
    if rho < 1:
        avg_waiting_time_ana = arrival_rate / (service_rate * (service_rate - arrival_rate))
        output.append(f"Analytical Average Waiting Time (Wq): {avg_waiting_time_ana:.4f} time units")
        output.append(f"Absolute Difference: {abs(avg_waiting_time_sim - avg_waiting_time_ana):.4f}\n")
    else:
        output.append("System is unstable (arrival rate >= service rate); endless queue forming.\n")
    return "\n".join(output)

def problem_3_inventory_simulation(days=10):
    output = []
    output.append("--- Problem 3: Inventory Demand Simulation ---")
    
    demands = [0, 1, 2, 3]
    probabilities = [0.10, 0.30, 0.40, 0.20]
    
    output.append(f"Simulating for {days} days with possible demands {demands} and probabilities {probabilities}")
    output.append("-" * 40)
    output.append(f"{'Day':<10} | {'Random Value (0-1)':<20} | {'Demand':<10}")
    output.append("-" * 40)
    
    total_demand = 0
    for day in range(1, days + 1):
        rand_val = random.random()
        
        if rand_val < 0.10:
            daily_demand = 0
        elif rand_val < 0.40:
            daily_demand = 1
        elif rand_val < 0.80:
            daily_demand = 2
        else:
            daily_demand = 3
            
        total_demand += daily_demand
        
        output.append(f"Day {day:<6} | {rand_val:<20.4f} | {daily_demand:<10}")
        
    output.append("-" * 40)
    output.append(f"Total Demand over {days} days: {total_demand}\n")
    return "\n".join(output)

class SimulationGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("OR Simulation GUI")
        self.root.geometry("820x650")
        
        # Create a style
        style = ttk.Style()
        style.configure("TButton", font=("Segoe UI", 10), padding=5)
        
        # Main label
        title_label = ttk.Label(root, text="Operations Research Simulation Models", font=("Segoe UI", 16, "bold"))
        title_label.pack(pady=15)
        
        # Output text area with monospace font for alignment
        self.output_text = scrolledtext.ScrolledText(root, wrap=tk.WORD, width=95, height=25, font=("Consolas", 10), bg="#f5f5f5")
        self.output_text.pack(pady=10, padx=20, fill=tk.BOTH, expand=True)
        
        # Buttons frame
        btn_frame = ttk.Frame(root)
        btn_frame.pack(pady=15)
        
        ttk.Button(btn_frame, text="Problem 1: Dice Start", command=self.run_prob_1).grid(row=0, column=0, padx=5)
        ttk.Button(btn_frame, text="Problems 2 & 4: Queueing", command=self.run_prob_2_4).grid(row=0, column=1, padx=5)
        ttk.Button(btn_frame, text="Problem 3: Inventory", command=self.run_prob_3).grid(row=0, column=2, padx=5)
        ttk.Button(btn_frame, text="Execute All", command=self.run_all).grid(row=0, column=3, padx=5)
        
        ttk.Separator(btn_frame, orient="vertical").grid(row=0, column=4, padx=10, sticky="ns")
        
        ttk.Button(btn_frame, text="Clear Output", command=self.clear_output).grid(row=0, column=5, padx=5)

    def write_output(self, text):
        self.output_text.configure(state='normal')
        self.output_text.insert(tk.END, text + "\n")
        # Scroll to the bottom
        self.output_text.see(tk.END)
        self.output_text.configure(state='disabled')
        
    def clear_output(self):
        self.output_text.configure(state='normal')
        self.output_text.delete(1.0, tk.END)
        self.output_text.configure(state='disabled')

    def run_prob_1(self):
        self.write_output("Running Problem 1 simulation... Please wait.")
        self.root.update()
        result = problem_1_dice_simulation()
        self.write_output(result)
        
    def run_prob_2_4(self):
        self.write_output("Running Problem 2 & 4 simulation... Please wait.")
        self.root.update()
        result = problem_2_and_4_queueing_simulation()
        self.write_output(result)

    def run_prob_3(self):
        self.write_output("Running Problem 3 simulation... Please wait.")
        self.root.update()
        result = problem_3_inventory_simulation()
        self.write_output(result)
        
    def run_all(self):
        self.clear_output()
        self.run_prob_1()
        self.run_prob_2_4()
        self.run_prob_3()

if __name__ == "__main__":
    random.seed(42) # Seed for reproducibility
    root = tk.Tk()
    app = SimulationGUI(root)
    root.mainloop()
