let trendChartInstance = null;
let categoryChartInstance = null;

// Initialize Dashboard on load
document.addEventListener("DOMContentLoaded", () => {
    fetchDashboardData();
    fetchBudgetsData();
    setupSidebarNavigation();
});

// Setup Sidebar Navigation
function setupSidebarNavigation() {
    const sidebarItems = document.querySelectorAll('#sidebarMenu li');
    const views = document.querySelectorAll('.view-section');

    sidebarItems.forEach(item => {
        item.addEventListener('click', () => {
            // Remove active class from all items
            sidebarItems.forEach(i => i.classList.remove('active'));
            // Add active class to clicked item
            item.classList.add('active');

            // Hide all views
            views.forEach(view => {
                view.style.display = 'none';
                view.classList.remove('active');
            });

            // Show target view
            const targetViewId = 'view-' + item.getAttribute('data-view');
            const targetView = document.getElementById(targetViewId);
            if (targetView) {
                targetView.style.display = 'block';
                // Small delay for CSS animations if any
                setTimeout(() => targetView.classList.add('active'), 10);
            }
        });
    });
}

// Global State for Settings
let currentCurrency = 'INR';
let currencyLocales = {
    'INR': 'en-IN',
    'USD': 'en-US',
    'EUR': 'de-DE',
    'GBP': 'en-GB'
};

// Format Currency
const formatCurrency = (value) => {
    return new Intl.NumberFormat(currencyLocales[currentCurrency], {
        style: 'currency',
        currency: currentCurrency
    }).format(value);
};

// Fetch Dashboard Data from FastAPI backend
async function fetchDashboardData() {
    try {
        const response = await fetch('/api/dashboard');
        if (!response.ok) {
            console.warn("No data available. Please upload a CSV.");
            return;
        }
        const data = await response.json();
        
        updateKPIs(data.kpis);
        renderTrendChart(data.charts.trends);
        renderCategoryChart(data.charts.categories);
        updateTransactionsTable(data.transactions);
        
    } catch (error) {
        console.error("Error fetching data:", error);
    }
}

// Update KPI DOM elements
function updateKPIs(kpis) {
    document.getElementById('kpi-income').innerText = formatCurrency(kpis["Total Income"]);
    document.getElementById('kpi-expense').innerText = formatCurrency(kpis["Total Expense"]);
    document.getElementById('kpi-savings').innerText = formatCurrency(kpis["Net Savings"]);
    document.getElementById('kpi-rate').innerText = kpis["Savings Rate (%)"] + "%";
}

// Render Monthly Trends Line Chart using Chart.js
function renderTrendChart(trendsData) {
    const ctx = document.getElementById('trendChart').getContext('2d');
    
    if (trendChartInstance) {
        trendChartInstance.destroy();
    }
    
    // Set global Chart.js defaults for dark theme
    Chart.defaults.color = '#94a3b8';
    Chart.defaults.borderColor = '#334155';
    
    trendChartInstance = new Chart(ctx, {
        type: 'line',
        data: {
            labels: trendsData.labels,
            datasets: [
                {
                    label: 'Income',
                    data: trendsData.income,
                    borderColor: '#10b981',
                    backgroundColor: 'rgba(16, 185, 129, 0.1)',
                    borderWidth: 2,
                    tension: 0.4,
                    fill: true
                },
                {
                    label: 'Expense',
                    data: trendsData.expense,
                    borderColor: '#ef4444',
                    backgroundColor: 'rgba(239, 68, 68, 0.0)',
                    borderWidth: 2,
                    tension: 0.4
                }
            ]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: { position: 'top' }
            },
            scales: {
                y: {
                    beginAtZero: true,
                    grid: { color: '#334155' }
                },
                x: {
                    grid: { display: false }
                }
            }
        }
    });
}

// Render Category Donut Chart
function renderCategoryChart(catData) {
    const ctx = document.getElementById('categoryChart').getContext('2d');
    
    if (categoryChartInstance) {
        categoryChartInstance.destroy();
    }
    
    // Modern color palette
    const bgColors = [
        '#3b82f6', '#ef4444', '#10b981', '#f59e0b', 
        '#8b5cf6', '#ec4899', '#14b8a6', '#f43f5e'
    ];
    
    categoryChartInstance = new Chart(ctx, {
        type: 'doughnut',
        data: {
            labels: catData.labels,
            datasets: [{
                data: catData.values,
                backgroundColor: bgColors,
                borderWidth: 0,
                hoverOffset: 5
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            cutout: '70%',
            plugins: {
                legend: { 
                    position: 'right',
                    labels: { color: '#f8fafc', padding: 20, usePointStyle: true }
                }
            }
        }
    });
}

// Update Recent Transactions Table
function updateTransactionsTable(transactions) {
    const tbody = document.querySelector('#transactionsTable tbody');
    tbody.innerHTML = ''; // Clear existing
    
    transactions.forEach(txn => {
        const isIncome = ["Salary", "Freelance", "Dividend"].includes(txn.Category);
        const amountClass = isIncome ? 'color-income' : 'color-expense';
        const sign = isIncome ? '+' : '-';
        
        const tr = document.createElement('tr');
        tr.innerHTML = `
            <td>${txn.Date}</td>
            <td>${txn.Description}</td>
            <td><span class="tag">${txn.Category}</span></td>
            <td>${txn.Account}</td>
            <td class="${amountClass}">${sign} ${formatCurrency(txn.Amount)}</td>
        `;
        tbody.appendChild(tr);
    });
}

// Handle CSV Upload
async function uploadData() {
    const fileInput = document.getElementById('csvFileInput');
    const statusText = document.getElementById('uploadStatus');
    
    if (!fileInput.files.length) {
        statusText.innerText = "Please select a file first.";
        statusText.style.color = "#ef4444";
        return;
    }
    
    const file = fileInput.files[0];
    const formData = new FormData();
    formData.append('file', file);
    
    statusText.innerText = "Uploading & Processing...";
    statusText.style.color = "#3b82f6";
    
    try {
        const response = await fetch('/api/upload', {
            method: 'POST',
            body: formData
        });
        
        if (response.ok) {
            statusText.innerText = "Upload Successful!";
            statusText.style.color = "#10b981";
            // Refresh dashboard
            fetchDashboardData();
        } else {
            const err = await response.json();
            statusText.innerText = "Error: " + err.error;
            statusText.style.color = "#ef4444";
        }
    } catch (error) {
        console.error("Upload error:", error);
        statusText.innerText = "Upload failed.";
        statusText.style.color = "#ef4444";
    }
}

// Handle Quick Add Transaction
async function addTransaction(event) {
    event.preventDefault();
    
    const date = document.getElementById('txnDate').value;
    const desc = document.getElementById('txnDesc').value;
    const amount = document.getElementById('txnAmount').value;
    const account = document.getElementById('txnAccount').value;
    const statusText = document.getElementById('addStatus');
    
    statusText.innerText = "Adding...";
    statusText.style.color = "#3b82f6";
    
    try {
        const response = await fetch('/api/transactions', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
                date: date,
                description: desc,
                amount: parseFloat(amount),
                account: account
            })
        });
        
        if (response.ok) {
            const result = await response.json();
            statusText.innerText = `Added as ${result.category}!`;
            statusText.style.color = "#10b981";
            
            // Clear form
            document.getElementById('quickAddForm').reset();
            
            // Refresh dashboard
            fetchDashboardData();
            
            // Clear status message after 3 seconds
            setTimeout(() => {
                statusText.innerText = "";
            }, 3000);
        } else {
            statusText.innerText = "Error adding transaction.";
            statusText.style.color = "#ef4444";
        }
    } catch (error) {
        console.error("Add error:", error);
        statusText.innerText = "Failed to add.";
        statusText.style.color = "#ef4444";
    }
}

// Fetch Budget Data
async function fetchBudgetsData() {
    try {
        const response = await fetch('/api/budgets');
        if (!response.ok) return;
        const data = await response.json();
        
        const tbody = document.querySelector('#budgetTable tbody');
        tbody.innerHTML = '';
        
        data.status.forEach(b => {
            const tr = document.createElement('tr');
            const statusColor = b.Status.includes('Overbudget') ? 'color: #ef4444; font-weight: bold;' : 'color: #10b981; font-weight: bold;';
            
            tr.innerHTML = `
                <td>${b.Category}</td>
                <td>${formatCurrency(b.Budget)}</td>
                <td>${formatCurrency(b['Actual Spend'])}</td>
                <td>${formatCurrency(b.Remaining)}</td>
                <td style="${statusColor}">${b.Status}</td>
            `;
            tbody.appendChild(tr);
        });
        
    } catch (error) {
        console.error("Error fetching budgets:", error);
    }
}

// Handle Set Budget Form
async function setBudget(event) {
    event.preventDefault();
    const category = document.getElementById('budgetCategory').value;
    const amount = document.getElementById('budgetAmount').value;
    const statusText = document.getElementById('budgetStatus');
    
    statusText.innerText = "Saving...";
    statusText.style.color = "#3b82f6";
    
    try {
        const response = await fetch('/api/budgets', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ category, amount: parseFloat(amount) })
        });
        
        if (response.ok) {
            statusText.innerText = "Budget Saved!";
            statusText.style.color = "#10b981";
            document.getElementById('budgetForm').reset();
            fetchBudgetsData(); // Refresh the table
            
            setTimeout(() => statusText.innerText = "", 3000);
        }
    } catch (error) {
        statusText.innerText = "Error saving budget.";
        statusText.style.color = "#ef4444";
    }
}

// Download Excel Report
function downloadReport() {
    window.location.href = '/api/export';
}

// Handle Theme Change
function changeTheme() {
    const theme = document.getElementById('themeSelect').value;
    if (theme === 'light') {
        document.body.classList.add('light-theme');
    } else {
        document.body.classList.remove('light-theme');
    }
    // Re-render charts to update colors based on CSS vars
    // Small delay to let CSS apply
    setTimeout(() => {
        if (trendChartInstance) renderTrendChart(trendChartInstance.data.datasets); // Requires slightly deeper refactor to re-fetch or store raw data, but for now we just rely on fetchDashboardData
        fetchDashboardData();
    }, 100);
}

// Handle Currency Change
function changeCurrency() {
    currentCurrency = document.getElementById('currencySelect').value;
    // Re-fetch data to re-format the dom elements
    fetchDashboardData();
    fetchBudgetsData();
}

// Handle Clear All Data
async function resetData() {
    if (!confirm("Are you sure you want to delete all data? This cannot be undone.")) return;
    
    const statusText = document.getElementById('resetStatus');
    statusText.innerText = "Clearing data...";
    statusText.style.color = "#ef4444";
    
    try {
        const response = await fetch('/api/data', { method: 'DELETE' });
        if (response.ok) {
            statusText.innerText = "All data cleared successfully!";
            statusText.style.color = "#10b981";
            
            // Re-fetch to clear UI
            fetchDashboardData();
            fetchBudgetsData();
            
            setTimeout(() => statusText.innerText = "", 3000);
        } else {
            statusText.innerText = "Failed to clear data.";
        }
    } catch (error) {
        statusText.innerText = "Error connecting to server.";
    }
}
