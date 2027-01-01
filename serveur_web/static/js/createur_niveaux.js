var c = document.getElementById("canvasNiv");
var c_grille = document.getElementById("canvasGrille");
var ctx = c.getContext("2d");
var ctxGrille = c_grille.getContext("2d");

var zone = document.getElementById("zone_canvas");
var largeurInput = document.getElementById("canvasWidth");

var tailleBloc = 16; // 16 dans le jeu, mais sera re-adapté ici
var w = 0;
var h = 0;
var n_lig = 15; // FIXE
var n_col = Number(largeurInput.value);

var grille = false;
var stylo = false;

var blocs = creer_tableau(n_col); // Tilemap
var bloc0 = document.getElementById("bloc0"); // Vraiment pas très beau mon code
var bloc1 = document.getElementById("bloc1");
var bloc2 = document.getElementById("bloc2");
var bloc3 = document.getElementById("bloc3");
var bloc4 = document.getElementById("bloc4");
var bloc5 = document.getElementById("bloc5");
var bloc6 = document.getElementById("bloc6");

var csvInput = document.getElementById('btn_importer');

// -1   VIDE
// 0    DEBUT DU NIVEAU
// 1    VENTOUSE (TETE) (FIN/DRAPEAU)
// 2    VENTOUSE (MANCHE)
// 3    EAU (SURFACE) (OBSTACLE)
// 4    EAU (PROFONDEUR) (OBSTACLE)
// 5    POUBELLES (OBSTACLE)
// 6    BRIQUES
const clrs = [bloc0, bloc1, bloc2, bloc3, bloc4, bloc5, bloc6];
var clr_actuel = 6; // TODO: Limiter le placement des blocs 0 (spawn) et 1 (fin)

c.addEventListener("pointerdown", debut_dessin);
c.addEventListener("pointermove", deplacer);
c.addEventListener("pointerup", finir_dessin);
c.addEventListener("pointercancel", finir_dessin);

window.addEventListener("resize", adapter_canvas);

largeurInput.addEventListener("change", changer_largeur);
csvInput.addEventListener("change", importer);

adapter_canvas();

function creer_tableau(largeur) {
    var tableau = [];
    for (let y = 0; y < n_lig; y++) {
        tableau.push([]);
        for (let x = 0; x < largeur; x++) {
            tableau[y].push(-1);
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

    afficher_grille();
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
            if (blocs[y][x] != -1) {
                var img = clrs[blocs[y][x]];
                ctx.drawImage(
                    img,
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
    let curseur = pos_curseur(e)[1];

    let x = curseur[0];
    let y = curseur[1];
    
    if (!stylo) return;

    if (x < 0 || x >= n_col || y < 0 || y >= n_lig) {
        return;
    }

    blocs[y][x] = clr_actuel;
    
    afficher_blocs();
}

function deplacer(e) {
    let curseur = pos_curseur(e)[1];

    let x = curseur[0];
    let y = curseur[1];

    document.getElementById("positionSouris").textContent =
        "Position : " + x + ", " + y;
    
    dessiner(e);
}

function pos_curseur(e){
    var cl_rect = c.getBoundingClientRect();

    var posX = e.clientX - cl_rect.left;
    var posY = e.clientY - cl_rect.top;

    var x = Math.floor(posX / tailleBloc);
    var y = Math.floor(posY / tailleBloc);

    return [[posX, posY], [x, y]];
}

function activer_dessin(i) {
    clr_actuel = i;
}

function convertir_to_csv(tilemap) {
    var csv_sortie = "";
    for (let lig of tilemap) {
        csv_sortie += lig.toString() + "\n";
    }
    return csv_sortie;
}

function convertir_to_array(csv) {
    var array_sortie = [];
    var lignes = csv.split("\n");
    lignes.pop();

    for (let lig of lignes) {
        array_sortie.push(lig.split(","));
    }

    // Conversion en int, peut-etre pas necessaire ?
    for (let i = 0; i < array_sortie.length; i++) {
        for (let j = 0; j < array_sortie[0].length; j++) {
            array_sortie[i][j] = Number(array_sortie[i][j]);
        }
    }

    return array_sortie;
}

function exporter() {
    let csv = convertir_to_csv(blocs);
    console.log(csv);
}

function importer(event) {
    const file = event.target.files[0];
    const reader = new FileReader();
    reader.onload = function(e) {
        const csvData = e.target.result;

        var tilemap_import = convertir_to_array(csvData);
        largeurInput.value = tilemap_import[0].length;

        n_col = largeurInput.value;
        blocs = tilemap_import;
        afficher_blocs();
    }
    if (file) {
        reader.readAsText(file);
    }
}
