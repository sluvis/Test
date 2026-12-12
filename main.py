from flask import Flask, render_template, request, redirect
import ast
import math
import itertools

app = Flask("Tiny TSP")


def calculate_tsp(locations):
    """Find the shortest TSP tour starting and ending at (0, 0)."""
    start = (0,0)
    best_dist = float("inf")
    best_path = None

    for perm in itertools.permutations(locations):
        path = [start] + list(perm) + [start]
        total_dist = sum(math.dist(path[i], path[i + 1]) for i in range(len(path) - 1))
        if total_dist < best_dist:
            best_dist = total_dist
            best_path = path

    return round(best_dist, 3), best_path


@app.route("/")
@app.route("/locations")
def homepage():
    # If no locations parameter was passed, render the homepage
    if 'locations' not in request.args:
        return render_template("homepage.html")

    locations_str = request.args.get('locations')

    # Validate and parse the input string into Python objects
    try:
        locations = ast.literal_eval(locations_str)
        if not isinstance(locations, list) or len(locations) == 0:
            return render_template("homepage.html", error="input not valid")
        for location in locations:
            if not isinstance(location, tuple) or len(location) != 2:
                return render_template("homepage.html", error="input not valid")
            if not isinstance(location[0], (int, float)) or not isinstance(location[1], (int, float)):
                return render_template("homepage.html", error="input not valid")
            if isinstance(location[0], bool) or isinstance(location[1], bool):
                return render_template("homepage.html", error="input not valid")
    except Exception:
        return render_template("homepage.html", error="input not valid")

    # Compute shortest path
    length, path = calculate_tsp(locations)
    steps = [(i + 1, path[i], path[i + 1]) for i in range(len(path) - 1)]

    return render_template("locations.html", locations=locations, length=length, path=path, steps=steps)


@app.errorhandler(404)
def invalid_route(error):
    return redirect("/")


if __name__ == "__main__":
    app.run(debug=True)
