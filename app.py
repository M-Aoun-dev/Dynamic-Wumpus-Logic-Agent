from flask import Flask, render_template, jsonify
import random

app = Flask(__name__)

ROWS, COLS = 4, 4
PIT_COUNT = 3

state = {}

def neighbors(r, c):
    dirs = [(-1,0),(1,0),(0,-1),(0,1)]
    return [(r+dr, c+dc) for dr,dc in dirs if 0<=r+dr<ROWS and 0<=c+dc<COLS]

def generate_world():
    global state
    cells = [(r,c) for r in range(ROWS) for c in range(COLS) if (r,c)!=(0,0)]
    random.shuffle(cells)

    pits = set(cells[:PIT_COUNT])
    wumpus = cells[PIT_COUNT]

    state = {
        "agent": [0,0],
        "pits": list(pits),
        "wumpus": list(wumpus),
        "visited": [[False]*COLS for _ in range(ROWS)],
        "alive": True
    }

@app.route("/")
def home():
    generate_world()
    return render_template("index.html")

@app.route("/state")
def get_state():
    return jsonify(state)

@app.route("/step")
def step():
    global state

    if not state["alive"]:
        return jsonify(state)

    r, c = state["agent"]
    state["visited"][r][c] = True

    neigh = neighbors(r,c)
    nr, nc = random.choice(neigh)
    state["agent"] = [nr, nc]

    if [nr,nc] in state["pits"] or [nr,nc] == state["wumpus"]:
        state["alive"] = False

    return jsonify(state)

if __name__ == "__main__":
    app.run(debug=True)