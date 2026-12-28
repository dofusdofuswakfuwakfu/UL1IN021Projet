var c = document.getElementById("canvasNiv");
var c_grille = document.getElementById("canvasGrille");
var ctx = c.getContext("2d");
var ctxGrille = c_grille.getContext("2d");

var zone = document.getElementById("zone_canvas");
var largeurInput = document.getElementById("canvasWidth");

var tailleBloc = 16; // 16 dans le jeu, mais sera re-adapté ici
var w = 0;
var h = 0;
var n_lig = 16; // FIXE
var n_col = Number(largeurInput.value);

var grille = false;
var stylo = false;
var mode = 'dessin';

var blocs = creer_tableau(n_col); // Tilemap

const clrs = ['white', 'brown', 'green', 'blue']; // TODO: Sprites des blocs
var clr_actuel = 1; // Le 0 sera désigné pour l'effaceur

c.addEventListener("pointerdown", debut_dessin);
c.addEventListener("pointermove", function(e) {
    if (stylo) {
        dessiner(e);
    }
});
c.addEventListener("pointerup", finir_dessin);
c.addEventListener("pointercancel", finir_dessin);

window.addEventListener("resize", adapter_canvas);

largeurInput.addEventListener("change", changer_largeur);

adapter_canvas();

function creer_tableau(largeur) {
    var tableau = [];
    for (let y = 0; y < n_lig; y++) {
        tableau.push([]);
        for (let x = 0; x < largeur; x++) {
            tableau[y].push(0);
        }
    }
    return tableau;
}

function adapter_canvas() {
    tailleBloc = Math.max(1, Math.floor(zone.parentElement.clientHeight / n_lig));

    w = n_col * tailleBloc;
    h = n_lig * tailleBloc;

    c.width = w;
    c.height = h;

    c_grille.width = w;
    c_grille.height = h;

    zone.style.width = w + "px";
    zone.style.height = h + "px";

    afficher_blocs();
}

function changer_largeur() {
    var nouvelle_largeur = Number(largeurInput.value);

    if (nouvelle_largeur < 12) {
        nouvelle_largeur = 12;
    }

    if (nouvelle_largeur > 256) {
        nouvelle_largeur = 256;
    }

    largeurInput.value = nouvelle_largeur;
    var anciens_blocs = blocs;
    n_col = nouvelle_largeur;
    blocs = creer_tableau(n_col);

    for (let y = 0; y < n_lig; y++) {
        for (
            let x = 0;
            x < Math.min(anciens_blocs[y].length, n_col);
            x++
        ) {
            blocs[y][x] = anciens_blocs[y][x];
        }
    }
    adapter_canvas();
}


function afficher_blocs() {
    ctx.clearRect(0, 0, w, h);
    for (let y = 0; y < n_lig; y++) {
        for (let x = 0; x < n_col; x++) {
            if (blocs[y][x] != 0) {
                ctx.fillStyle = clrs[blocs[y][x]];
                ctx.fillRect(
                    x * tailleBloc,
                    y * tailleBloc,
                    tailleBloc,
                    tailleBloc
                );
            }
        }
    }
}

function afficher_grille() {
    ctxGrille.clearRect(0, 0, w, h);

    if (grille == false) return;

    ctxGrille.strokeStyle = "black";

    for (let i = 0; i <= n_lig; i++) {
        ctxGrille.beginPath();
        ctxGrille.moveTo(0, i * tailleBloc);
        ctxGrille.lineTo(w, i * tailleBloc);
        ctxGrille.stroke();
    }

    for (let i = 0; i <= n_col; i++) {
        ctxGrille.beginPath();
        ctxGrille.moveTo(i * tailleBloc, 0);
        ctxGrille.lineTo(i * tailleBloc, h);
        ctxGrille.stroke();
    }
}

function dessiner_grille() {
    grille = document.getElementById("btn_grille").checked;
    afficher_grille();
}

function reinit(ctx) {
    blocs = creer_tableau(n_col);
    afficher_blocs();
}

function debut_dessin(e){
    stylo = true;
    c.setPointerCapture(e.pointerId);
    dessiner(e);
}

function finir_dessin(){
    stylo = false;
}

function dessiner(e) {
    var cl_rect = c.getBoundingClientRect();
    var posX = e.clientX - cl_rect.left;
    var posY = e.clientY - cl_rect.top;

    var x = Math.floor(posX / tailleBloc);
    var y = Math.floor(posY / tailleBloc);

    document.getElementById("positionSouris").textContent = x + ", " + y;
    
    if (!stylo) return;

    if (x < 0 || x >= n_col || y < 0 || y >= n_lig) {
        return;
    }

    if (mode == 'dessin') {
        blocs[y][x] = clr_actuel;
    }
    else if (mode == 'effaceur') {
    blocs[y][x] = 0;
    }
    
    afficher_blocs();
}

function activer_dessin(i) {
    mode = 'dessin';
    clr_actuel = i;
}

function activer_effaceur() {
    mode = 'effaceur';
}
