var c = document.getElementById("canvasNiv");
var c_grille = document.getElementById("canvasGrille");
var ctx = c.getContext("2d");
var ctxGrille = c_grille.getContext("2d");

var w = c.width;
var h = c.height;
var n_lig = 16;
var n_col = 128;

var grille = false;
var stylo = false;
var mode = 'dessin';

const clrs = ['brown', 'green', 'blue'];
var clr_actuel = clrs[0];

document.addEventListener('mousemove', dessiner);
document.addEventListener('mousedown', debut_dessin);
document.addEventListener('mouseup', finir_dessin);

function dessiner_grille(ctx){
    if (grille == false) {
        grille = true;
        for(let i = 1; i <= n_lig; i++){
            ctx.beginPath();
            ctx.moveTo(0, i*h/n_lig);
            ctx.lineTo(w, i*h/n_lig);
            ctx.stroke();
            }

        for(let i = 1; i <= n_col; i++){
            ctx.beginPath();
            ctx.moveTo(i*w/n_col, 0);
            ctx.lineTo(i*w/n_col, h);
            ctx.stroke();
            }
        ctx.beginPath()
    } else {
        reinit(ctx);
        grille = false;
    }
}

function reinit(ctx) {
    ctx.clearRect(0, 0, w, h);
}

function debut_dessin(e){
    stylo = true;
    dessiner(e);
}

function finir_dessin(){
    stylo = false;
    ctx.beginPath();
}

function dessiner(e) {
    var posX = e.clientX - c.getBoundingClientRect().left;
    var posY = e.clientY - c.getBoundingClientRect().top; 
    document.getElementById('positionSouris').textContent = `${posX}, ${posY}`;
    if (!stylo) return;
    if (mode == 'dessin') {
        ctx.fillStyle = clr_actuel;
        ctx.fillRect((Math.floor(posX/48, 1))*48, (Math.floor(posY/48, 1))*48, 48, 48);
    } else {
        ctx.clearRect((Math.floor(posX/48, 1))*48, (Math.floor(posY/48, 1))*48, 48, 48);
    };
}

function activer_dessin(i) {
    mode = 'dessin';
    clr_actuel = clrs[i-1];
}

function activer_effaceur() {
    mode = 'effaceur';
}