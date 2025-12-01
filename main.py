from flask import Flask, render_template, request
from graph import Graph, draw_graph

app = Flask(__name__)

@app.route("/", methods=["GET"])
def index():
    return render_template("index.html")

@app.route("/run", methods=["POST"])
def run():
    V = int(request.form["vertices"])
    E = int(request.form["edges"])
    edge_list = request.form["edge_list"].split(",")
    start = int(request.form["start"])
    goal = int(request.form["goal"])
    algorithm = request.form["algorithm"]
    max_depth = request.form.get("max_depth")

    g = Graph(V)
    edges = []
    for edge in edge_list:
        u, v = map(int, edge.split("-"))
        g.add_edge(u, v)
        edges.append((u, v))

    path = None
    if algorithm == "bfs":
        path = g.bfs(start, goal)
    elif algorithm == "dfs":
        path = g.dfs(start, goal)
    elif algorithm == "iddfs":
        if max_depth:
            path = g.iddfs(start, goal, int(max_depth))

    result = f"{algorithm.upper()} Path: {path}" if path else "No path found"

    # Draw graph with consistent layout
    draw_graph(V, edges, path)

    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)