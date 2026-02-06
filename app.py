from flask import Flask, render_template, request, flash, redirect, url_for
from planner import TravelPlanner, cities, graph

app = Flask(__name__)
app.secret_key = "your_secret_key"

# Initialize the travel planner
planner = TravelPlanner(cities, graph)

@app.route('/')
def home():
    return render_template('index.html', cities=cities)

@app.route('/plan_trip', methods=['POST'])
def plan_trip():
    try:
        start = request.form['start_city']
        end = request.form['end_city']
        budget = int(request.form['budget'])
        items = request.form['items_required'].split(',')
        start_date = request.form['start_date']
        end_date = request.form['end_date']

        if budget <= 0 or start == end:
            flash("Please enter a valid budget and different start/end cities.", "error")
            return redirect(url_for('home'))

        start_index = cities.index(start)
        end_index = cities.index(end)
        graph_img, best_path, alt_paths, total_distance = planner.visualize_routes(start_index, end_index)

        flash("Trip successfully planned!", "success")

        return render_template('result.html',
                               start_city=start,
                               end_city=end,
                               budget=budget,
                               items_required=[item.strip() for item in items],
                               start_date=start_date,
                               end_date=end_date,
                               shortest_path_distance=total_distance,
                               graph_image=graph_img,
                               best_path=best_path,
                               alternative_paths=alt_paths)

    except Exception as e:
        print("Error:", e)
        flash("Something went wrong. Please check your input and try again.", "error")
        return redirect(url_for('home'))

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
