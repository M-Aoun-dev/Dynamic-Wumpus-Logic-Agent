let running = false;

async function fetchState() {
    const res = await fetch("/state");
    return await res.json();
}

function draw(state) {
    const grid = document.getElementById("grid");
    grid.innerHTML = "";

    for (let r = 0; r < 4; r++) {
        for (let c = 0; c < 4; c++) {

            let div = document.createElement("div");
            div.className = "cell";

            if (state.agent[0] === r && state.agent[1] === c) {
                div.classList.add("agent");
                div.innerText = "🤖";
            }
            else if (state.visited[r][c]) {
                div.classList.add("safe");
            }

            if (!state.alive && (state.pits.some(p=>p[0]==r&&p[1]==c) ||
                (state.wumpus[0]==r && state.wumpus[1]==c))) {
                div.classList.add("danger");
                div.innerText = "💀";
            }

            grid.appendChild(div);
        }
    }
}

async function step() {
    const res = await fetch("/step");
    const state = await res.json();
    draw(state);
}

async function autoRun() {
    running = true;
    while (running) {
        await step();
        await new Promise(r => setTimeout(r, 500));
    }
}