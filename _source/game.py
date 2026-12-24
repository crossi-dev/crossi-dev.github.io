"""Planet Escaper: the section on the home page and its own page."""
PLAY = "https://planet-escaper.netlify.app"

def pic(m, up, file, w, h, alt, cap):
    return f'<figure class="pic pix"><img src="{up}assets/{file}" width="{w}" height="{h}" loading="lazy" alt="{alt}"><figcaption>{cap}</figcaption></figure>'

def section(m, up):
    t = m.t
    return m.proj("game", "game", "Planet Escaper", t("Personal project, in development and already playable.", "Proyecto personal, en desarrollo y ya se puede jugar."),
        t("A turn-based RPG for the browser. Four half-machine heroes climb a tower of five levels to catch the last ship.",
          "Un RPG por turnos para el navegador. Cuatro héroes mitad máquina suben una torre de cinco niveles para alcanzar la última nave."),
        t(["Dice, critical hits, hidden weak spots, robots that merge from one level to the next, and a final boss.", "Plain JavaScript and canvas, with no game engine. The pixel art is drawn by code and the music is original.", "Simulated battles tune the difficulty of each level."],
          ["Dados, golpes críticos, puntos débiles escondidos, robots que se fusionan de un nivel al otro y un jefe final.", "JavaScript y canvas, sin motor de juegos. El pixel art se dibuja con código y la música es original.", "Batallas simuladas ajustan la dificultad de cada nivel."]),
        t("About 23,000 lines, 17,000 of them tests.", "Unas 23.000 líneas, 17.000 de ellas de pruebas."),
        f'<a class="more" href="planet-escaper/">{t("Watch the video", "Ver el video")}</a><a class="more" href="{PLAY}">{t("Play it, in Spanish", "Jugarlo")}</a>',
        pic(m, up, "planet-escaper-title.webp", 1200, 590, t("Title screen: four small heroes on a rooftop look at a lit tower with a rocket on top, at night.", "Pantalla de inicio: cuatro héroes chicos en una terraza miran una torre iluminada con un cohete en la punta, de noche."), t("The title screen, drawn by the game itself.", "La pantalla de inicio, dibujada por el propio juego.")))

def page(m):
    t = m.t
    up = "../" if m.L == "en" else "../../"
    m.case("planet-escaper", "juego", "game", "Planet Escaper", t("A turn-based cyberpunk RPG that runs in the browser.", "Un RPG ciberpunk por turnos que corre en el navegador."),
      [(t("Project", "Proyecto"), t("Personal", "Personal")), (t("Status", "Estado"), t("In development, playable", "En desarrollo, ya se juega")), (t("Code", "Código"), t("Private", "Privado")), (t("Since", "Desde"), t("December 2026", "diciembre de 2026"))],
      t(["Four half-machine heroes climb a tower of five levels to catch the last ship. Each fight goes by turns, and every move shows its damage and its odds before you choose.",
         "The robots merge from one level to the next, and the last one is four bots in one body. Between levels, one hero gets an upgrade.",
         "It plays on a phone or a computer, with touch, keyboard or gamepad. The game is in Spanish."],
        ["Cuatro héroes mitad máquina suben una torre de cinco niveles para alcanzar la última nave. Cada pelea va por turnos, y cada movida muestra su daño y su puntería antes de que elijas.",
         "Los robots se fusionan de un nivel al otro, y el último es cuatro bots en un cuerpo. Entre niveles, un héroe recibe una mejora.",
         "Se juega en el celular o en la computadora, con pantalla táctil, teclado o joystick."]),
      pic(m, up, "planet-escaper-boss.webp", 1200, 610, t("Final battle: a huge spider-like machine with smaller robots faces the four heroes in front of a ship.", "Batalla final: una máquina enorme con forma de araña y robots más chicos frente a los cuatro héroes, delante de una nave."), t("The final boss, on level five.", "El jefe final, en el nivel cinco.")),
      [(t("Game", "Juego"), t("Plain JavaScript, with no game engine and no build step", "JavaScript puro, sin motor de juegos ni paso de compilación")), (t("Art and sound", "Arte y sonido"), t("Pixel art drawn by code on a canvas, and original music", "Pixel art dibujado con código en un canvas, y música original")),
       (t("Balance", "Dificultad"), t("Simulated battles tune the difficulty of each level", "Batallas simuladas ajustan la dificultad de cada nivel"))],
      [], "", t("Planet Escaper, a turn-based RPG for the browser in plain JavaScript and canvas: watch the video and play it.", "Planet Escaper, un RPG por turnos para el navegador en JavaScript y canvas: mirá el video y jugalo."),
      ("velora", "Velora"),
      f'<div class="actions"><a class="btn solid" href="{PLAY}">{t("Play it", "Jugarlo")}</a></div>',
      film=m.video("planet-escaper", up, t("Planet Escaper in 21 seconds, with the game\'s music", "Planet Escaper en 21 segundos, con la música del juego"),
        t("0:21, with the game\'s own music. Recorded from the build in progress. Level 3 was opened directly for the video.", "0:21, con la música del propio juego. Grabado con la versión en desarrollo. El nivel 3 se abrió directo para el video.")),
      own_size=m.size_block([(t("23,000", "23.000"), t("lines, more or less", "líneas, aproximadamente")), (t("17,000", "17.000"), t("of them are tests", "de ellas son pruebas")), ("5", t("levels", "niveles")), ("4", t("heroes", "héroes"))],
        t("Counted on December 24, 2026, on the branch with the latest work. I write software with Claude Code.", "Contado el 24 de diciembre de 2026, en la rama con el trabajo más nuevo. Escribo software con Claude Code.")))
