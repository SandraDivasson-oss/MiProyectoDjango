document.addEventListener("DOMContentLoaded", () => {
    const banner = document.getElementById("banner");
    if (!banner) return;

    let direccion = 1; // 1 = derecha, -1 = izquierda
    let pos = 0;

    // Animación de movimiento
    setInterval(() => {
        pos += direccion * 3; // velocidad
        banner.style.left = pos + "px";

        if (pos > window.innerWidth - banner.offsetWidth) {
            direccion = -1;
        } else if (pos < 0) {
            direccion = 1;
        }
    }, 20);

    // Animación de colores (celeste, blanco, amarillo)
    const colores = ["#74acdf", "#ffffff"];
    let indice = 0;

    setInterval(() => {
        banner.style.backgroundColor = colores[indice];
        indice = (indice + 1) % colores.length;
    }, 1000);
});
