from flask import Flask, request, render_template_string

app = Flask(__name__)

HTML_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>Budget Travel Finder</title>
    <style>
        body { font-family: Arial, sans-serif; max-width: 600px; margin: 0 auto; padding: 20px; }
        form { display: flex; flex-direction: column; gap: 10px; }
        input, button { padding: 8px; font-size: 16px; }
        button { background: #007BFF; color: white; border: none; cursor: pointer; }
        #results { margin-top: 20px; }
    </style>
</head>
<body>
    <h1>Budget Travel Finder</h1>
    <form method="GET" action="/">
        <label for="date">Travel Date:</label>
        <input type="date" id="date" name="date" required>
        <label for="budget">Budget (USD):</label>
        <input type="number" id="budget" name="budget" min="1" required>
        <button type="submit">Find Destinations</button>
    </form>
    <div id="results">
        {% if destinations %}
            <h2>Destinations for {{ date }} (${{ budget }}):</h2>
            <ul>
                {% for dest in destinations %}
                    <li>{{ dest }}</li>
                {% endfor %}
            </ul>
        {% elif date and budget %}
            <p>No destinations found for your budget and date.</p>
        {% endif %}
    </div>
</body>
</html>
"""

@app.route("/")
def home():
    date = request.args.get("date")
    budget = request.args.get("budget")
    destinations = []

    if date and budget:
        from budget_travel_finder import find_destinations
        from datetime import datetime
        date_obj = datetime.strptime(date, "%Y-%m-%d")
        destinations = find_destinations(date_obj, int(budget))

    return render_template_string(
        HTML_TEMPLATE,
        date=date,
        budget=budget,
        destinations=destinations
    )

if __name__ == "__main__":
    app.run(debug=True)