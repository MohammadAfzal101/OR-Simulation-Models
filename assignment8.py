import random
import numpy as np

def problem_1_dice_simulation(num_trials=100000):
    print("--- Problem 1: Dice-Throwing Experiment ---")
    # We will simulate rolling two six-sided dice.
    # The goal is to estimate the probability of the sum of the faces being 7.
    # Theoretical probability = 6 / 36 = 1/6 ≈ 0.1667
    
    count_sum_7 = 0
    
    for _ in range(num_trials):
        dice1 = random.randint(1, 6)
        dice2 = random.randint(1, 6)
        if (dice1 + dice2) == 7:
            count_sum_7 += 1
            
    prob_estimated = count_sum_7 / num_trials
    prob_theoretical = 1 / 6
    
    print(f"Number of simulated trials: {num_trials}")
    print(f"Estimated Probability of sum = 7: {prob_estimated:.4f}")
    print(f"Theoretical Probability of sum = 7: {prob_theoretical:.4f}")
    print(f"Margin of Error: {abs(prob_estimated - prob_theoretical):.4f}\n")


def problem_2_and_4_queueing_simulation(arrival_rate=3, service_rate=4, num_customers=50000):
    print("--- Problem 2 & 4: Single-Server Queue (M/M/1) Simulation ---")
    # Setting an M/M/1 queue with Arrival Rate (lambda) = 3 and Service Rate (mu) = 4 units/time
    # Inter-arrival times and service times are exponentially distributed.
    
    # Generate random exponential times using random.expovariate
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
            # Service starts either when the customer arrives, or when the previous customer finishes
            start = max(arrival_times[i], finish_service_times[i-1])
            
        start_service_times.append(start)
        
        # Waiting time = Time service starts - Time customer arrived
        wait = start - arrival_times[i]
        waiting_times.append(wait)
        
        finish = start + service_times[i]
        finish_service_times.append(finish)
        
    avg_waiting_time_sim = sum(waiting_times) / num_customers
    
    print("Problem 2: Estimated Average Waiting Time")
    print(f"Simulated Average Waiting Time (Wq) for {num_customers} customers: {avg_waiting_time_sim:.4f} time units\n")
    
    print("Problem 4: Compare analytical vs simulation results")
    # Average waiting time in queue Wq = lambda / (mu * (mu - lambda))
    rho = arrival_rate / service_rate # Utilization factor
    
    if rho < 1:
        avg_waiting_time_ana = arrival_rate / (service_rate * (service_rate - arrival_rate))
        print(f"Analytical Average Waiting Time (Wq): {avg_waiting_time_ana:.4f} time units")
        print(f"Absolute Difference: {abs(avg_waiting_time_sim - avg_waiting_time_ana):.4f}\n")
    else:
        print("System is unstable (arrival rate >= service rate); endless queue forming.\n")


def problem_3_inventory_simulation(days=10):
    print("--- Problem 3: Inventory Demand Simulation ---")
    # Simulating demand using random numbers. 
    # Let's say daily demand follows a defined discrete probability distribution:
    # Demand | Probability
    #   0    |   0.10
    #   1    |   0.30
    #   2    |   0.40
    #   3    |   0.20
    
    demands = [0, 1, 2, 3]
    probabilities = [0.10, 0.30, 0.40, 0.20]
    
    print(f"Simulating for {days} days with possible demands {demands} and probabilities {probabilities}")
    print("-" * 40)
    print(f"{'Day':<10} | {'Random Value (0-1)':<20} | {'Demand':<10}")
    print("-" * 40)
    
    total_demand = 0
    # Using basic loop-based simulation
    for day in range(1, days + 1):
        rand_val = random.random()
        
        # Manual discrete selection instead of random.choices to show raw simulation approach
        if rand_val < 0.10:
            daily_demand = 0
        elif rand_val < 0.40: # 0.10 + 0.30
            daily_demand = 1
        elif rand_val < 0.80: # 0.40 + 0.40
            daily_demand = 2
        else:                 # Remaining 0.20
            daily_demand = 3
            
        total_demand += daily_demand
        
        print(f"Day {day:<6} | {rand_val:<20.4f} | {daily_demand:<10}")
        
    print("-" * 40)
    print(f"Total Demand over {days} days: {total_demand}\n")

if __name__ == "__main__":
    # Seed for reproducibility
    random.seed(42)
    
    problem_1_dice_simulation()
    problem_2_and_4_queueing_simulation()
    problem_3_inventory_simulation()
    
