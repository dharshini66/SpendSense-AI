<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0"/>
  <title>Dashboard — SpendSense AI</title>
  <link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,300;0,9..144,600;1,9..144,300&family=DM+Sans:wght@300;400;500&display=swap" rel="stylesheet"/>
  <link rel="stylesheet" href="{{ url_for('static', filename='css/style.css') }}"/>
  <script src="https://cdn.jsdelivr.net/npm/chart.js@4.4.0/dist/chart.umd.min.js"></script>
</head>
<body class="dashboard-page">

  <!-- SIDEBAR -->
  <aside class="sidebar">
    <div class="sidebar-logo">
      <span class="logo-icon">💸</span>
      <span class="logo-text">SpendSense <em>AI</em></span>
    </div>
    <nav class="sidebar-nav">
      <a href="{{ url_for('dashboard') }}" class="nav-item active">
        <span class="nav-icon">📊</span> Dashboard
      </a>
      <a href="{{ url_for('expenses') }}" class="nav-item">
        <span class="nav-icon">📝</span> Expenses
      </a>
      <a href="{{ url_for('budgets') }}" class="nav-item">
        <span class="nav-icon">🎯</span> Budgets
      </a>
      <a href="{{ url_for('insights') }}" class="nav-item">
        <span class="nav-icon">🤖</span> AI Insights
      </a>
      <a href="{{ url_for('reports') }}" class="nav-item">
        <span class="nav-icon">📅</span> Reports
      </a>
    </nav>
    <div class="sidebar-bottom">
      <div class="sidebar-user">
        <div class="user-avatar">{{ session['user_name'][0] | upper }}</div>
        <div class="user-info">
          <div class="user-name">{{ session['user_name'] }}</div>
          <div class="user-email">{{ session['user_email'] }}</div>
        </div>
      </div>
      <a href="{{ url_for('logout') }}" class="logout-btn">Log out</a>
    </div>
  </aside>

  <!-- MAIN CONTENT -->
  <main class="dashboard-main">

    <!-- TOP BAR -->
    <div class="topbar">
      <div class="topbar-left">
        <h1 class="page-title">Dashboard</h1>
        <p class="page-sub">Welcome back, {{ session['user_name'].split()[0] }} 👋</p>
      </div>
      <div class="topbar-right">
        <button class="btn-primary" onclick="document.getElementById('add-modal').style.display='flex'">+ Add Expense</button>
      </div>
    </div>

    <!-- SUMMARY CARDS -->
    <div class="summary-grid">
      <div class="summary-card pink">
        <div class="card-label">Total This Month</div>
        <div class="card-value">₹{{ total_this_month | default('0') }}</div>
        <div class="card-trend">{{ month_change | default('+0%') }} vs last month</div>
      </div>
      <div class="summary-card mint">
        <div class="card-label">Total Saved</div>
        <div class="card-value">₹{{ total_saved | default('0') }}</div>
        <div class="card-trend">This month</div>
      </div>
      <div class="summary-card lavender">
        <div class="card-label">Health Score</div>
        <div class="card-value">{{ health_score | default('—') }}<span class="card-unit">/100</span></div>
        <div class="card-trend">{{ health_label | default('Not enough data yet') }}</div>
      </div>
      <div class="summary-card peach">
        <div class="card-label">Top Category</div>
        <div class="card-value card-val-sm">{{ top_category | default('—') }}</div>
        <div class="card-trend">Highest spend</div>
      </div>
    </div>

    <!-- CHARTS ROW -->
    <div class="charts-row">
      <div class="chart-card">
        <div class="chart-header">
          <h2>Monthly Trend</h2>
          <span class="chart-sub">Last 6 months</span>
        </div>
        <canvas id="trendChart" height="220"></canvas>
      </div>
      <div class="chart-card">
        <div class="chart-header">
          <h2>By Category</h2>
          <span class="chart-sub">This month</span>
        </div>
        <canvas id="pieChart" height="220"></canvas>
      </div>
    </div>

    <!-- AI INSIGHT BANNER -->
    <div class="ai-banner">
      <div class="ai-icon">🤖</div>
      <div class="ai-content">
        <div class="ai-label">AI Insight of the Day</div>
        <div class="ai-text">{{ ai_insight | default("Log at least 5 expenses to unlock your first AI insight!") }}</div>
      </div>
      <a href="{{ url_for('insights') }}" class="ai-link">View all insights →</a>
    </div>

    <!-- RECENT EXPENSES -->
    <div class="table-card">
      <div class="table-header">
        <h2>Recent Expenses</h2>
        <a href="{{ url_for('expenses') }}" class="view-all">View all →</a>
      </div>
      {% if recent_expenses %}
      <table class="expense-table">
        <thead>
          <tr>
            <th>Date</th>
            <th>Description</th>
            <th>Category</th>
            <th>Method</th>
            <th>Amount</th>
            <th></th>
          </tr>
        </thead>
        <tbody>
          {% for exp in recent_expenses %}
          <tr>
            <td class="td-date">{{ exp.date }}</td>
            <td class="td-desc">{{ exp.description }}</td>
            <td><span class="cat-badge cat-{{ exp.category | lower | replace(' ','-') }}">{{ exp.category }}</span></td>
            <td class="td-method">{{ exp.payment_method }}</td>
            <td class="td-amount">₹{{ exp.amount }}</td>
            <td class="td-actions">
              <a href="{{ url_for('edit_expense', id=exp.id) }}" class="action-btn edit">✏️</a>
              <a href="{{ url_for('delete_expense', id=exp.id) }}" class="action-btn delete" onclick="return confirm('Delete this expense?')">🗑️</a>
            </td>
          </tr>
          {% endfor %}
        </tbody>
      </table>
      {% else %}
      <div class="empty-state">
        <div class="empty-icon">📭</div>
        <p>No expenses yet. Add your first one!</p>
        <button class="btn-primary" onclick="document.getElementById('add-modal').style.display='flex'">+ Add Expense</button>
      </div>
      {% endif %}
    </div>

  </main>

  <!-- ADD EXPENSE MODAL -->
  <div class="modal-overlay" id="add-modal" style="display:none">
    <div class="modal">
      <div class="modal-header">
        <h2>Add Expense</h2>
        <button class="modal-close" onclick="document.getElementById('add-modal').style.display='none'">✕</button>
      </div>
      <form method="POST" action="{{ url_for('add_expense') }}" class="modal-form">
        <div class="field-row">
          <div class="field-group">
            <label>Amount (₹)</label>
            <input type="number" name="amount" step="0.01" placeholder="0.00" required/>
          </div>
          <div class="field-group">
            <label>Date</label>
            <input type="date" name="date" required/>
          </div>
        </div>
        <div class="field-group">
          <label>Description</label>
          <input type="text" name="description" placeholder="e.g. Grocery shopping" required/>
        </div>
        <div class="field-row">
          <div class="field-group">
            <label>Category</label>
            <select name="category" required>
              <option value="">Select…</option>
              <option>Food & Dining</option>
              <option>Transport</option>
              <option>Shopping</option>
              <option>Entertainment</option>
              <option>Utilities</option>
              <option>Health</option>
              <option>Education</option>
              <option>Other</option>
            </select>
          </div>
          <div class="field-group">
            <label>Payment Method</label>
            <select name="payment_method">
              <option>UPI</option>
              <option>Cash</option>
              <option>Credit Card</option>
              <option>Debit Card</option>
              <option>Net Banking</option>
            </select>
          </div>
        </div>
        <button type="submit" class="btn-primary btn-block">Save Expense</button>
      </form>
    </div>
  </div>

  <script src="{{ url_for('static', filename='js/dashboard.js') }}"></script>
  <script>
    // Chart data injected from Flask
    const trendLabels = {{ trend_labels | tojson | default('["Jan","Feb","Mar","Apr","May","Jun"]') }};
    const trendData   = {{ trend_data   | tojson | default('[0,0,0,0,0,0]') }};
    const pieLabels   = {{ pie_labels   | tojson | default('["Food","Transport","Shopping","Other"]') }};
    const pieData     = {{ pie_data     | tojson | default('[0,0,0,0]') }};
  </script>
</body>
</html>