"""Config de este apunte para motor_apuntes. Ver contrato-fragmento.md del
paquete (motor_apuntes) para el vocabulario de los fragmentos.

Dos configs: CFG arma el apunte completo (fuentes/sintesis/ -> ./), CFG_RESUMEN
arma la subpagina de repaso conceptual (fuentes/resumen/ -> resumen/). Cada una
es una llamada independiente a motor_apuntes.armar.construir().

Paleta: lavanda, para distinguirse a simple vista de Aprendizaje Automatico
(turquesa) cuando estan deployados juntos. No se toca al migrar al motor
compartido: es la identidad que ya conocen los lectores.
"""

PALETA_LIGHT = """:root {
      color-scheme: light;
      --bg: #faf8ff;
      --surface: #ffffff;
      --surface-2: #f2eefc;
      --ink: #241f33;
      --muted: #6f6885;
      --line: #e5dff5;
      --accent: #7455d8;
      --accent-2: #eee9fd;
      --accent-ink: #4e35a3;
      --warm: #96591c;
      --warm-bg: #fdf2e1;
      --danger: #a63a56;
      --danger-bg: #fdebf0;
      --blue: #276b93;
      --blue-bg: #e6f2f8;
      --ok: #35704a;
      --ok-bg: #e9f5ec;
      --exam: #a83a7d;
      --exam-bg: #fceaf4;
      --hl-yellow: #ffe08a;
      --hl-mint: #a8e6c8;
      --hl-pink: #ffc1d2;
      --hl-blue: #cdc4ff;
      --shadow: 0 18px 55px rgba(56, 38, 88, .08);
      --radius: 18px;
      --sidebar: 292px;
    }"""

PALETA_DARK = """html[data-theme="dark"] {
      color-scheme: dark;
      --bg: #16121f;
      --surface: #201a2d;
      --surface-2: #2b2340;
      --ink: #f2eefa;
      --muted: #aca3bd;
      --line: #3a2f52;
      --accent: #c0a5fb;
      --accent-2: #322449;
      --accent-ink: #e9deff;
      --warm: #f0b766;
      --warm-bg: #3b2c19;
      --danger: #f097ad;
      --danger-bg: #3f2029;
      --blue: #7ec8e8;
      --blue-bg: #16323f;
      --ok: #86cf9b;
      --ok-bg: #1a2f21;
      --exam: #e79ac9;
      --exam-bg: #3a1f31;
      --hl-yellow: #6f5a18;
      --hl-mint: #1f5c40;
      --hl-pink: #6e3549;
      --hl-blue: #443577;
      --shadow: 0 18px 55px rgba(0, 0, 0, .3);
    }"""

CFG = {
    "clave": "distribuidos",
    "codigo": "TA050",
    "catedra": "Roca",
    "autores": ["flopeztancredi"],
    "prefijo_ls": "sd",
    "titulo_tab": "Sistemas Distribuidos (75.74) - Apunte completo",
    "marca": "Sistemas Distribuidos",
    "h1": "Sistemas Distribuidos",
    "hero": ("Apunte completo de la materia 75.74 (FIUBA), armado sobre las "
             "diapositivas de la cátedra, las clases grabadas, la "
             "bibliografía y 12 finales reales."),
    "descripcion": "Apunte completo de Sistemas Distribuidos (75.74, FIUBA)",
    "theme_color": "#7455d8",
    "favicon_hex": "7455d8",
    "boton_extra_href": "resumen/",
    "boton_extra_texto": "Resumen",
    "grupos": [
        ("Fundamentos", [
            ("u01", "01", "Introducción a Sistemas Distribuidos"),
            ("u02", "02", "Multitasking y comunicaciones"),
            ("u03", "03", "Paralelización, nombres y documentación"),
        ]),
        ("Diseño y comunicación", [
            ("u04", "04", "Layers, interfaces, protocolos y REST"),
            ("u05", "05", "Mensajes, grupos, middlewares y MOMs"),
            ("u06", "06", "Práctica de diseño multicomputing"),
            ("u07", "07", "Patrones de comunicación y ZeroMQ"),
        ]),
        ("Arquitecturas y datos", [
            ("u09", "09", "Arquitecturas distribuidas simples"),
            ("u10", "10", "Distribución y coordinación de procesos"),
            ("u11", "11", "Sistemas elásticos y alta disponibilidad"),
            ("u13", "13", "Data intensive applications"),
        ]),
        ("Escala y cloud", [
            ("u15", "15", "Arquitecturas de gran escala"),
            ("u16", "16", "SOA, cloud, PaaS y BigTable"),
        ]),
        ("Fallos, consenso y tiempo", [
            ("u17", "17", "Tolerancia a fallos"),
            ("u19", "19", "Algoritmos de consenso"),
            ("u20", "20", "Tiempo, relojes, orden y estado"),
            ("u21", "21", "Sistemas de tiempo real"),
        ]),
        ("Para el final", [
            ("autoev", "P", "Autoevaluación: finales resueltos"),
            ("glosario", "G", "Glosario"),
        ]),
    ],
    "paleta_light": PALETA_LIGHT,
    "paleta_dark": PALETA_DARK,
}

CFG_RESUMEN = {
    "clave": "distribuidos-resumen",
    "autores": ["flopeztancredi"],
    "prefijo_ls": "sd-resumen",
    "titulo_tab": "Resumen conceptual | Sistemas Distribuidos (75.74)",
    "marca": "Sistemas Distribuidos",
    "h1": "Resumen conceptual de Sistemas Distribuidos",
    "hero": ("Una explicación autocontenida, ordenada por problemas y "
              'decisiones de diseño. <a href="../">Abrir el apunte '
              "completo</a>."),
    "descripcion": ("Resumen conceptual y autocontenido de Sistemas "
                     "Distribuidos (75.74, FIUBA)"),
    "theme_color": "#7455d8",
    "favicon_hex": "7455d8",
    "boton_extra_href": "../",
    "boton_extra_texto": "Apunte completo",
    "grupos": [
        ("Fundamentos", [
            ("r01", "01", "Modelo distribuido y diseño"),
            ("r02", "02", "Concurrencia y comunicación local"),
            ("r03", "03", "Paralelización y arquitectura física"),
        ]),
        ("Comunicación", [
            ("r04", "04", "Protocolos e invocación remota"),
            ("r05", "05", "Patrones, middleware y mensajería"),
            ("r06", "06", "Cómputo distribuido"),
        ]),
        ("Escala y datos", [
            ("r07", "07", "Escala, disponibilidad y cloud"),
            ("r08", "08", "Datos distribuidos"),
            ("r09", "09", "App Engine y BigTable"),
            ("r10", "10", "Diseño de gran escala"),
        ]),
        ("Corrección distribuida", [
            ("r11", "11", "Fallos, coordinación y transacciones"),
            ("r12", "12", "Tiempo, orden y snapshots"),
            ("r13", "13", "Consenso y elección de líder"),
            ("r14", "14", "Sistemas de tiempo real"),
        ]),
    ],
    "paleta_light": PALETA_LIGHT,
    "paleta_dark": PALETA_DARK,
}
