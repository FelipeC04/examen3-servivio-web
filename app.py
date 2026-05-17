from flask import Flask, render_template_string
import datetime
import socket

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Servicio Telemático - Examen 3</title>
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body {
            font-family: 'Segoe UI', sans-serif;
            background: linear-gradient(135deg, #0f0c29, #302b63, #24243e);
            min-height: 100vh;
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: flex-start;
            color: white;
            padding: 40px 20px;
        }
        .container {
            text-align: center;
            padding: 50px;
            background: rgba(255,255,255,0.05);
            border-radius: 20px;
            backdrop-filter: blur(10px);
            border: 1px solid rgba(255,255,255,0.1);
            max-width: 700px;
            width: 100%;
            margin-bottom: 40px;
        }
        .badge {
            display: inline-block;
            background: #00d4ff;
            color: #000;
            padding: 6px 18px;
            border-radius: 20px;
            font-size: 13px;
            font-weight: bold;
            margin-bottom: 20px;
            letter-spacing: 1px;
        }
        h1 { font-size: 2.5rem; margin-bottom: 10px; }
        .subtitle { color: #aaa; margin-bottom: 40px; font-size: 1.1rem; }
        .cards {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 15px;
            margin-bottom: 30px;
        }
        .card {
            background: rgba(255,255,255,0.08);
            padding: 20px;
            border-radius: 12px;
            border: 1px solid rgba(255,255,255,0.1);
        }
        .card .label { font-size: 11px; color: #888; text-transform: uppercase; letter-spacing: 1px; }
        .card .value { font-size: 1.1rem; font-weight: bold; margin-top: 5px; color: #00d4ff; }
        .status {
            display: inline-flex;
            align-items: center;
            gap: 8px;
            background: rgba(0,255,100,0.1);
            border: 1px solid rgba(0,255,100,0.3);
            padding: 10px 25px;
            border-radius: 30px;
            color: #00ff64;
            font-weight: bold;
        }
        .dot {
            width: 10px; height: 10px;
            background: #00ff64;
            border-radius: 50%;
            animation: pulse 1.5s infinite;
        }
        @keyframes pulse {
            0%, 100% { opacity: 1; }
            50% { opacity: 0.3; }
        }
        footer { margin-top: 30px; color: #555; font-size: 13px; }

        /* JUEGO */
        .game-container {
            text-align: center;
            padding: 30px;
            background: rgba(255,255,255,0.05);
            border-radius: 20px;
            border: 1px solid rgba(255,255,255,0.1);
            max-width: 700px;
            width: 100%;
        }
        .game-title { font-size: 1.8rem; margin-bottom: 5px; }
        .game-subtitle { color: #aaa; font-size: 0.95rem; margin-bottom: 20px; }
        #game-wrapper {
            background: #000;
            border-radius: 12px;
            padding: 16px;
            display: inline-flex;
            flex-direction: column;
            align-items: center;
            gap: 12px;
            border: 1px solid rgba(255,255,255,0.15);
        }
        #score-bar {
            display: flex;
            justify-content: space-between;
            width: 420px;
            font-size: 14px;
            color: #fff;
            font-family: monospace;
        }
        #pacman-canvas { border-radius: 8px; display: block; }
        #controls { display: flex; flex-direction: column; align-items: center; gap: 6px; margin-top: 4px; }
        .ctrl-row { display: flex; gap: 6px; }
        .ctrl-btn {
            width: 36px; height: 36px;
            background: #222;
            border: 1px solid #444;
            border-radius: 6px;
            color: #fff;
            font-size: 16px;
            display: flex; align-items: center; justify-content: center;
            cursor: pointer; user-select: none;
        }
        .ctrl-btn:active { background: #444; }
        #msg { color: #FFD700; font-size: 14px; font-family: monospace; letter-spacing: 1px; min-height: 20px; }
        #start-btn {
            background: #FFD700; color: #000;
            border: none; border-radius: 8px;
            padding: 8px 28px; font-size: 14px;
            font-weight: bold; cursor: pointer;
            letter-spacing: 1px;
        }
        #start-btn:hover { background: #ffe44d; }
    </style>
</head>
<body>

    <!-- SECCION INFO DEL SERVIDOR -->
    <div class="container">
        <div class="badge">🐳 Desplegado con Docker</div>
        <h1>Servicio Telemático</h1>
        <p class="subtitle">Examen 3 — Servicios en Contenedores</p>
        <div class="cards">
            <div class="card">
                <div class="label">Servidor</div>
                <div class="value">{{ hostname }}</div>
            </div>
            <div class="card">
                <div class="label">Tecnología</div>
                <div class="value">Flask + Docker</div>
            </div>
            <div class="card">
                <div class="label">Fecha y Hora</div>
                <div class="value">{{ fecha }}</div>
            </div>
            <div class="card">
                <div class="label">Nube</div>
                <div class="value">AWS EC2</div>
            </div>
        </div>
        <div class="status">
            <div class="dot"></div>
            Servicio activo y funcionando
        </div>
        <footer>Servicios Telemáticos — Universidad</footer>
    </div>

    <!-- SECCION JUEGO PAC-MAN -->
    <div class="game-container">
        <div class="game-title">🎮 Pac-Man</div>
        <p class="game-subtitle">Usa las flechas del teclado o los botones para moverte</p>

        <div id="game-wrapper">
            <div id="score-bar">
                <span>PUNTOS: <span id="score">0</span></span>
                <span>VIDAS: <span id="lives">❤️❤️❤️</span></span>
                <span>NIVEL: <span id="level">1</span></span>
            </div>
            <canvas id="pacman-canvas" width="420" height="420"></canvas>
            <div id="msg">Presiona INICIAR para jugar</div>
            <button id="start-btn">INICIAR</button>
            <div id="controls">
                <div class="ctrl-row"><div class="ctrl-btn" data-dir="up">↑</div></div>
                <div class="ctrl-row">
                    <div class="ctrl-btn" data-dir="left">←</div>
                    <div class="ctrl-btn" data-dir="down">↓</div>
                    <div class="ctrl-btn" data-dir="right">→</div>
                </div>
            </div>
        </div>
    </div>

<script>
const canvas = document.getElementById('pacman-canvas');
const ctx = canvas.getContext('2d');
const CELL = 20, COLS = 21, ROWS = 21;

// Mapa: 1=pared, 2=punto, 3=punto grande, 4=casa fantasmas, 0=vacio
const MAP_TEMPLATE = [
  [1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1],
  [1,2,2,2,2,2,2,2,2,2,1,2,2,2,2,2,2,2,2,2,1],
  [1,3,1,1,2,1,1,1,2,1,1,1,2,1,1,1,2,1,1,3,1],
  [1,2,1,1,2,1,1,1,2,1,1,1,2,1,1,1,2,1,1,2,1],
  [1,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,1],
  [1,2,1,1,2,1,2,1,1,1,1,1,1,1,2,1,2,1,1,2,1],
  [1,2,2,2,2,1,2,2,2,2,1,2,2,2,2,1,2,2,2,2,1],
  [1,1,1,1,2,1,1,1,0,0,0,0,0,1,1,1,2,1,1,1,1],
  [1,1,1,1,2,1,0,0,0,0,0,0,0,0,0,1,2,1,1,1,1],
  [1,1,1,1,2,1,0,1,1,4,4,4,1,1,0,1,2,1,1,1,1],
  [0,0,0,0,2,0,0,1,4,4,4,4,4,1,0,0,2,0,0,0,0],
  [1,1,1,1,2,1,0,1,1,1,1,1,1,1,0,1,2,1,1,1,1],
  [1,1,1,1,2,1,0,0,0,0,0,0,0,0,0,1,2,1,1,1,1],
  [1,1,1,1,2,1,0,1,1,1,1,1,1,1,0,1,2,1,1,1,1],
  [1,2,2,2,2,2,2,2,2,2,1,2,2,2,2,2,2,2,2,2,1],
  [1,2,1,1,2,1,1,1,2,1,1,1,2,1,1,1,2,1,1,2,1],
  [1,3,2,1,2,2,2,2,2,2,0,2,2,2,2,2,2,1,2,3,1],
  [1,1,2,1,2,1,2,1,1,1,1,1,1,1,2,1,2,1,2,1,1],
  [1,2,2,2,2,1,2,2,2,2,1,2,2,2,2,1,2,2,2,2,1],
  [1,2,1,1,1,1,1,1,2,1,1,1,2,1,1,1,1,1,1,2,1],
  [1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1],
];

const GHOST_COLORS = ['#FF0000','#FFB8FF','#00FFFF','#FFB852'];
let map, pacman, ghosts, score, lives, gameLoop, running, mouthAngle, mouthDir;

function initGame() {
    // Reinicia el estado del juego
    map = MAP_TEMPLATE.map(r => [...r]);
    score = 0; lives = 3;
    mouthAngle = 0.25; mouthDir = 1;
    pacman = {x:10, y:16, dir:{x:0,y:0}, next:{x:0,y:0}};
    ghosts = [
        {x:9,y:9,dir:{x:1,y:0},color:GHOST_COLORS[0],scared:false,scaredTimer:0},
        {x:10,y:9,dir:{x:-1,y:0},color:GHOST_COLORS[1],scared:false,scaredTimer:0},
        {x:11,y:9,dir:{x:0,y:1},color:GHOST_COLORS[2],scared:false,scaredTimer:0},
        {x:10,y:10,dir:{x:0,y:-1},color:GHOST_COLORS[3],scared:false,scaredTimer:0},
    ];
    updateUI();
}

function updateUI() {
    document.getElementById('score').textContent = score;
    document.getElementById('lives').textContent = '❤️'.repeat(Math.max(0,lives));
}

function canMove(x,y) {
    // Verifica si una celda es transitable
    if(x<0||x>=COLS||y<0||y>=ROWS) return true;
    return map[y][x] !== 1;
}

function moveGhost(g) {
    const dirs = [{x:1,y:0},{x:-1,y:0},{x:0,y:1},{x:0,y:-1}];
    const nx = g.x + g.dir.x, ny = g.y + g.dir.y;
    if(canMove(nx,ny) && map[ny]?.[nx] !== 4) {
        g.x = (nx+COLS)%COLS; g.y = (ny+ROWS)%ROWS;
    } else {
        const valid = dirs.filter(d => {
            const tx=(g.x+d.x+COLS)%COLS, ty=(g.y+d.y+ROWS)%ROWS;
            return canMove(tx,ty) && map[ty][tx]!==4 && !(d.x===-g.dir.x&&d.y===-g.dir.y);
        });
        g.dir = valid.length>0 ? valid[Math.floor(Math.random()*valid.length)] : {x:-g.dir.x,y:-g.dir.y};
    }
    if(g.scared&&g.scaredTimer>0) g.scaredTimer--;
    if(g.scaredTimer===0) g.scared=false;
}

function tick() {
    // Animacion de boca de pac-man
    mouthAngle += 0.08*mouthDir;
    if(mouthAngle>=0.35||mouthAngle<=0.02) mouthDir*=-1;

    // Movimiento de pac-man
    const nx=(pacman.x+pacman.next.x+COLS)%COLS, ny=(pacman.y+pacman.next.y+ROWS)%ROWS;
    if(canMove(nx,ny)) pacman.dir={...pacman.next};
    const mx=(pacman.x+pacman.dir.x+COLS)%COLS, my=(pacman.y+pacman.dir.y+ROWS)%ROWS;
    if(canMove(mx,my)) { pacman.x=mx; pacman.y=my; }

    // Comer puntos
    const cell = map[pacman.y][pacman.x];
    if(cell===2){ map[pacman.y][pacman.x]=0; score+=10; updateUI(); }
    if(cell===3){ map[pacman.y][pacman.x]=0; score+=50; updateUI();
        ghosts.forEach(g=>{g.scared=true;g.scaredTimer=40;}); }

    // Mover fantasmas
    ghosts.forEach(g=>moveGhost(g));

    // Colisiones con fantasmas
    ghosts.forEach(g=>{
        if(g.x===pacman.x&&g.y===pacman.y){
            if(g.scared){ g.scared=false; g.scaredTimer=0; score+=200; updateUI();
                g.x=10; g.y=9; }
            else{ lives--; updateUI();
                pacman.x=10; pacman.y=16; pacman.dir={x:0,y:0}; pacman.next={x:0,y:0};
                if(lives<=0) endGame(false); }
        }
    });

    if(map.flat().filter(c=>c===2||c===3).length===0) endGame(true);
    draw();
}

function draw() {
    ctx.fillStyle='#000'; ctx.fillRect(0,0,canvas.width,canvas.height);

    // Dibujar mapa
    for(let r=0;r<ROWS;r++){
        for(let c=0;c<COLS;c++){
            const v=map[r][c], px=c*CELL, py=r*CELL;
            if(v===1){
                ctx.fillStyle='#1a3a6e'; ctx.fillRect(px,py,CELL,CELL);
                ctx.strokeStyle='#3a6abf'; ctx.strokeRect(px+1,py+1,CELL-2,CELL-2);
            } else if(v===2){
                ctx.fillStyle='#FFD700'; ctx.beginPath();
                ctx.arc(px+CELL/2,py+CELL/2,2.5,0,Math.PI*2); ctx.fill();
            } else if(v===3){
                ctx.fillStyle='#FFD700'; ctx.beginPath();
                ctx.arc(px+CELL/2,py+CELL/2,5,0,Math.PI*2); ctx.fill();
            }
        }
    }

    // Dibujar pac-man
    const px=pacman.x*CELL+CELL/2, py=pacman.y*CELL+CELL/2;
    let angle=pacman.dir.x===1?0:pacman.dir.x===-1?Math.PI:pacman.dir.y===-1?Math.PI*1.5:Math.PI*0.5;
    ctx.fillStyle='#FFD700'; ctx.beginPath();
    ctx.moveTo(px,py);
    ctx.arc(px,py,CELL/2-1,angle+mouthAngle*Math.PI,(angle+(2-mouthAngle))*Math.PI);
    ctx.closePath(); ctx.fill();

    // Dibujar fantasmas
    ghosts.forEach(g=>{
        const gx=g.x*CELL+CELL/2, gy=g.y*CELL+CELL/2, r=CELL/2-1;
        ctx.fillStyle=g.scared?(g.scaredTimer<15?'#fff':'#0000CC'):g.color;
        ctx.beginPath();
        ctx.arc(gx,gy-2,r,Math.PI,0);
        ctx.lineTo(gx+r,gy+r);
        for(let i=0;i<3;i++){
            ctx.quadraticCurveTo(gx+r-(i*2/3*2*r)-r/3,gy+r-4,gx+r-(i+1)*2/3*2*r,gy+r);
        }
        ctx.lineTo(gx-r,gy-2); ctx.closePath(); ctx.fill();
        if(!g.scared){
            ctx.fillStyle='#fff';
            ctx.beginPath(); ctx.arc(gx-4,gy-4,3,0,Math.PI*2); ctx.fill();
            ctx.beginPath(); ctx.arc(gx+4,gy-4,3,0,Math.PI*2); ctx.fill();
            ctx.fillStyle='#000';
            ctx.beginPath(); ctx.arc(gx-3,gy-4,1.5,0,Math.PI*2); ctx.fill();
            ctx.beginPath(); ctx.arc(gx+5,gy-4,1.5,0,Math.PI*2); ctx.fill();
        }
    });
}

function endGame(won) {
    clearInterval(gameLoop); running=false;
    document.getElementById('msg').textContent = won ? '🎉 GANASTE! +'+score+' pts' : '💀 GAME OVER — '+score+' pts';
    document.getElementById('start-btn').textContent='REINICIAR';
}

function startGame() {
    if(running) clearInterval(gameLoop);
    initGame(); running=true;
    document.getElementById('msg').textContent='';
    document.getElementById('start-btn').textContent='REINICIAR';
    gameLoop=setInterval(tick,120);
}

// Botones de control en pantalla
document.getElementById('start-btn').addEventListener('click',startGame);
document.querySelectorAll('.ctrl-btn').forEach(btn=>{
    btn.addEventListener('click',()=>{
        const d=btn.dataset.dir;
        if(d==='up') pacman.next={x:0,y:-1};
        else if(d==='down') pacman.next={x:0,y:1};
        else if(d==='left') pacman.next={x:-1,y:0};
        else if(d==='right') pacman.next={x:1,y:0};
    });
});

// Teclado
document.addEventListener('keydown',e=>{
    if(e.key==='ArrowUp'||e.key==='w') pacman.next={x:0,y:-1};
    else if(e.key==='ArrowDown'||e.key==='s') pacman.next={x:0,y:1};
    else if(e.key==='ArrowLeft'||e.key==='a') pacman.next={x:-1,y:0};
    else if(e.key==='ArrowRight'||e.key==='d') pacman.next={x:1,y:0};
});

initGame(); draw();
</script>
</body>
</html>
"""

@app.route("/")
def home():
    # Ruta principal que muestra la pagina web con el juego
    return render_template_string(HTML,
        hostname=socket.gethostname(),
        fecha=datetime.datetime.now().strftime("%d/%m/%Y %H:%M:%S")
    )

@app.route("/health")
def health():
    # Ruta para verificar que el servicio esta vivo
    return {"status": "ok", "timestamp": str(datetime.datetime.now())}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=80)
