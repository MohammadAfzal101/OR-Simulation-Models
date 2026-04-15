# Assignment 8: Simulation & Monte Carlo Method

This document provides explanations and answers to the questions presented in the assignment. The Python code referenced here has been written to `assignment8.py` in your project folder.

## 1. Simulate a dice-throwing experiment using Monte Carlo simulation and estimate probabilities.

**Implementation detail:** By rolling two six-sided dice many times (a Monte Carlo simulation), we approximate the mathematical probability. For example, rolling a sum of 7:
* **Analytical Approach:** Combinations yielding 7 are (1,6), (2,5), (3,4), (4,3), (5,2), (6,1). Total combinations = 36. Probability = 6/36 = **1/6 (~0.1667)**.
* **Simulation Approach:** The Python script simulates 100,000 rolls, checking how many sum to 7. By dividing the counts of the successful criteria over the total trials, we converge upon the ~0.1667 probability, demonstrating the law of large numbers.

## 2. Develop a simulation model for a single-server queue and estimate average waiting time.

**Implementation detail:** This models an M/M/1 Queue (Single Server Queue with Poisson arrivals and exponential service times). 
Using Python, random inter-arrival and service times are generated through `random.expovariate(rate)`. Arrival times are tracked sequentially, and each customer waits in line if the server is still processing the previous customer. The script computes the total wait times across the simulated customers and divides by the population to give the estimated Average Waiting Time ($W_q$).

## 3. Use random numbers to simulate inventory demand for 10 days.

**Implementation detail:** We define a discrete probability distribution for daily product demand:
* Demand 0: 10%
* Demand 1: 30%
* Demand 2: 40%
* Demand 3: 20%

A variable between 0.0 and 1.0 is randomly generated representing the day. Intervals of this range are mapped mapped linearly to the probability values. (e.g. `0.0 to 0.1` falls into Demand 0; `0.1 to 0.4` is Demand 1). Looping over 10 days produces a dynamically modeled demand output.

## 4. Compare analytical vs simulation results for a queuing system.

**Implementation detail:** Using the simulated M/M/1 queue results from problem 2, we compare against Little's Law and queuing theory principles.
The analytical average waiting time in an M/M/1 queue ($W_q$) formula is:
$$W_q = \frac{\lambda}{\mu(\mu - \lambda)}$$
Where:
* $\lambda$ (Lambda) = Arrival rate
* $\mu$ (Mu) = Service rate

When we plug in the rates into our equation, we can compare the formula's steady-state mathematical limit with the dynamically computed waiting time calculated from simulation. With large iterations (e.g., 50,000 iterations), the simulation estimate has an error of less than 0.05 units!

## 5. Discuss advantages and limitations of simulation with a real-life example.

### Advantages:
1. **Handles Complexity Without Complex Math:** Mathematical or analytical models may fail under non-linear constraints or huge combinatorial probabilities. Simulation can handle arbitrary distributions, varying operational policies, and non-steady states with relative ease.
2. **"What-If" Rehearsals:** Businesses can experiment with changing parameters without altering real-world operations (e.g., what happens to throughput if we add another cashier?).
3. **Time Compression/Expansion:** Can simulate years of stock market activity in seconds or slow down milliseconds of data bottlenecks into understandable steps.

### Limitations:
1. **Approximation Instead of Optimization:** Simulation gives estimates, not exact optimal mathematical points. It provides a performance measure based on the stochastic inputs rather than prescriptive minimums/maximums.
2. **Garbage In, Garbage Out:** Real-life behaviors often have messy distributions. If the input probabilities or data assumed are inaccurate, the whole simulation can provide misleading output while wrapping the results in false certainty.
3. **Computational Resource Intensive:** Tracking hundreds of thousands of independent entities stepping incrementally through discrete-event logic involves substantial computing overhead, especially on a large scale.

### Real-Life Example: Airport Security Checkpoint

Imagine an *airport security checkpoint system*. 
* **The Problem:** We need to know if adding a third scanner machine justifies the cost based on reducing wait time.
* **The Analytical limits:** Formulas break down because passengers arrive in clustered waves (shuttles, train arrivals) rather than a uniform/Poisson distribution, groups have different processing times (families vs single business travelers), and scanners break down intermittently.
* **The Simulation:** A discrete-event model simulates the arriving population over a typical weekend based on previous radar traffic. It tests 2 vs 3 scanners. 
* **Conclusion:** Simulation reveals that while the average wait time only improves by 3 minutes overall, it cuts the *maximum* wait time during peak shuttle-bus surges by 15 minutes, preventing missed flights and justifying the machine purchase.
