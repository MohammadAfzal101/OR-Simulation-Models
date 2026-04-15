function switchTab(tabId) {
    // Hide all tabs
    document.querySelectorAll('.tab-content').forEach(tab => {
        tab.classList.remove('active');
    });
    // Remove active class from all nav items
    document.querySelectorAll('.sidebar li').forEach(li => {
        li.classList.remove('active');
    });
    
    // Show selected tab
    document.getElementById(tabId).classList.add('active');
    
    // Add active class to clicked nav item
    const index = tabId === 'prob1' ? 0 : tabId === 'prob2' ? 1 : 2;
    document.querySelectorAll('.sidebar li')[index].classList.add('active');
}

function generateRandomExp(rate) {
    return -Math.log(1 - Math.random()) / rate;
}

function runDiceSim() {
    const btn = document.querySelector('#prob1 .btn');
    btn.innerHTML = "Simulating...";
    
    setTimeout(() => {
        const numTrials = parseInt(document.getElementById('trials-input').value) || 100000;
        let countSum7 = 0;

        for (let i = 0; i < numTrials; i++) {
            const dice1 = Math.floor(Math.random() * 6) + 1;
            const dice2 = Math.floor(Math.random() * 6) + 1;
            if (dice1 + dice2 === 7) {
                countSum7++;
            }
        }

        const probEst = countSum7 / numTrials;
        const probTheo = 1 / 6;
        const error = Math.abs(probEst - probTheo);

        const resDiv = document.getElementById('res-prob1');
        resDiv.innerHTML = `
            <div class="res-card">
                <span class="label">Number of Trials</span>
                <span class="value">${numTrials.toLocaleString()}</span>
            </div>
            <div style="display:flex; gap:16px;">
                <div class="res-card" style="flex:1">
                    <span class="label">Estimated Probability (Sum = 7)</span>
                    <span class="value">${probEst.toFixed(4)}</span>
                </div>
                <div class="res-card" style="flex:1">
                    <span class="label">Theoretical Probability</span>
                    <span class="value">${probTheo.toFixed(4)}</span>
                </div>
            </div>
            <div class="res-card">
                <span class="label">Margin of Error</span>
                <span class="value" style="color:#f43f5e;">${error.toFixed(5)}</span>
            </div>
        `;
        
        btn.innerHTML = "Run Simulation";
    }, 50);
}

function runQueueSim() {
    const btn = document.querySelector('#prob2 .btn');
    btn.innerHTML = "Simulating...";

    setTimeout(() => {
        let arrivalRate = parseFloat(document.getElementById('arr-rate').value) || 3;
        let serviceRate = parseFloat(document.getElementById('srv-rate').value) || 4;
        let numCustomers = parseInt(document.getElementById('cust-num').value) || 50000;

        let totalWaitTime = 0;
        let prevArrivalTime = 0;
        let prevFinishTime = 0;

        for (let i = 0; i < numCustomers; i++) {
            let interArrival = generateRandomExp(arrivalRate);
            let serviceTime = generateRandomExp(serviceRate);
            
            let arrivalTime = prevArrivalTime + interArrival;
            
            let startService = 0;
            if (i === 0) {
                startService = arrivalTime;
            } else {
                startService = Math.max(arrivalTime, prevFinishTime);
            }
            
            let waitTime = startService - arrivalTime;
            totalWaitTime += waitTime;
            
            let finishTime = startService + serviceTime;
            
            prevArrivalTime = arrivalTime;
            prevFinishTime = finishTime;
        }

        let avgWaitSim = totalWaitTime / numCustomers;
        let rho = arrivalRate / serviceRate;
        
        let outputHTML = `
            <div class="res-card">
                <span class="label">Simulated Average Waiting Time (Wq)</span>
                <span class="value">${avgWaitSim.toFixed(4)} <small style="font-size: 0.9rem; color: #94a3b8;">time units</small></span>
            </div>
        `;

        if (rho < 1) {
            let avgWaitAna = arrivalRate / (serviceRate * (serviceRate - arrivalRate));
            let diff = Math.abs(avgWaitSim - avgWaitAna);
            outputHTML += `
                <div style="display:flex; gap:16px;">
                    <div class="res-card" style="flex:1">
                        <span class="label">Analytical Expected Wq</span>
                        <span class="value">${avgWaitAna.toFixed(4)}</span>
                    </div>
                    <div class="res-card" style="flex:1">
                        <span class="label">Absolute Difference</span>
                        <span class="value" style="color:#10b981;">${diff.toFixed(5)}</span>
                    </div>
                </div>
            `;
        } else {
            outputHTML += `
                <div class="res-card" style="border-left: 4px solid #ef4444;">
                    <span class="label">System Status</span>
                    <span class="value" style="color:#ef4444; font-size:1.2rem;">Unstable (λ >= μ)</span>
                    <p style="color:#94a3b8; font-size:0.9rem; margin-top:8px;">Endless queue forming. Analytical model not applicable.</p>
                </div>
            `;
        }

        document.getElementById('res-prob2').innerHTML = outputHTML;
        btn.innerHTML = "Run Simulation";
    }, 50);
}

function runInventorySim() {
    const btn = document.querySelector('#prob3 .btn');
    btn.innerHTML = "Simulating...";

    setTimeout(() => {
        const days = parseInt(document.getElementById('days-input').value) || 10;
        
        let totalDemand = 0;
        let tableRows = '';

        for (let day = 1; day <= days; day++) {
            let randVal = Math.random();
            let demand = 0;

            if (randVal < 0.10) {
                demand = 0;
            } else if (randVal < 0.40) {
                demand = 1;
            } else if (randVal < 0.80) {
                demand = 2;
            } else {
                demand = 3;
            }

            totalDemand += demand;

            if (days <= 500) { 
                tableRows += `
                    <tr>
                        <td>Day ${day}</td>
                        <td style="font-family:monospace; color:#94a3b8;">${randVal.toFixed(4)}</td>
                        <td style="font-weight:600; color:#f8fafc;">${demand}</td>
                    </tr>
                `;
            }
        }

        let outputHTML = `
            <div class="res-card">
                <span class="label">Total Demand Over ${days} Days</span>
                <span class="value" style="color:#8b5cf6;">${totalDemand} <small style="font-size: 0.9rem; color: #94a3b8;">units</small></span>
            </div>
        `;

        if (days <= 500) {
            outputHTML += `
                <div style="max-height: 250px; overflow-y: auto; border: 1px solid rgba(255,255,255,0.05); border-radius: 8px;">
                    <table class="table-styled">
                        <thead>
                            <tr>
                                <th>Day</th>
                                <th>Random Value (0-1)</th>
                                <th>Generated Demand</th>
                            </tr>
                        </thead>
                        <tbody>
                            ${tableRows}
                        </tbody>
                    </table>
                </div>
            `;
        } else {
             outputHTML += `
                <p style="color:#94a3b8; padding: 10px; text-align: center;">Per-day table omitted due to large number of days (${days}).</p>
             `;
        }

        document.getElementById('res-prob3').innerHTML = outputHTML;
        btn.innerHTML = "Run Simulation";
    }, 50);
}
