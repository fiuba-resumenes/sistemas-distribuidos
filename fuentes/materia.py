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
    # Las claves no empiezan con "distribuidos-": el sw.js de la raiz (la
    # version vieja, servida antes en /) borra los caches con ese prefijo.
    # Y ninguna es prefijo de otra: cada SW borra los caches "<clave>-*".
    "clave": "roca-apunte",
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
    "clave": "roca-resumen",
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


# --- Cátedra Espina (TA050) ---------------------------------------------------
# Segundo apunte de la misma materia, dictada por otra cátedra con otro
# programa (papers: MapReduce, GFS, Raft, ZooKeeper, Dynamo, Spanner, Memcache,
# Kafka, MillWheel). Vive en espina/ (apunte) y espina/repaso/ (repaso final),
# con su propio estado en localStorage y su propio service worker. Comparte la
# paleta: es la misma materia, el selector de cátedra distingue los apuntes.
# Las claves ("espina-distribuidos", "espina-repaso") no son prefijo una de
# otra: cada SW borra los caches que empiezan con "<clave>-".

CFG_ESPINA = {
    "clave": "espina-distribuidos",
    "codigo": "TA050",
    "catedra": "Espina",
    "autores": ["echepereza"],
    "prefijo_ls": "sde",
    "titulo_tab": "Sistemas Distribuidos I (TA050, Espina) - Apunte completo",
    "marca": "Sistemas Distribuidos",
    "nombre_corto": "Distribuidos Espina",
    "h1": "Sistemas Distribuidos I (TA050)",
    "hero": ("Apunte de la cátedra Espina, armado sobre las notas de clase, los "
             "papers (MapReduce, GFS, Raft, ZooKeeper, Dynamo, Spanner, Memcache, "
             "Kafka, MillWheel) y 7 coloquios integradores resueltos. "
             '<a href="repaso/">Abrir el repaso final</a>.'),
    "descripcion": "Apunte completo de Sistemas Distribuidos I (TA050, cátedra Espina, FIUBA)",
    "theme_color": "#7455d8",
    "favicon_hex": "7455d8",
    "boton_extra_href": "repaso/",
    "boton_extra_texto": "Repaso final",
    "grupos": [
        ('Introducción y cómputo', [
            ('e00', '00', 'Cómo es el coloquio'),
            ('e01', '01', 'Qué es un sistema distribuido'),
            ('e02', '02', 'Cliente-servicio, HTTP y load balancers'),
            ('e03', '03', 'RPC (Remote Procedure Call)'),
            ('e04', '04', 'Semánticas de entrega e idempotencia'),
            ('e05', '05', 'Cinco eras de los sistemas distribuidos'),
            ('e06', '06', 'MapReduce'),
        ]),
        ('Storage y replicación', [
            ('e07', '07', 'Storage y sharding'),
            ('e08', '08', 'Replicación: state transfer y máquina de estados replicada'),
            ('e09', '09', 'El log'),
            ('e10', '10', 'Quién decide el orden: log externo, primary-backup, CDC'),
            ('e11', '11', 'Chain replication y split-brain'),
            ('e12', '12', 'GFS (Google File System)'),
        ]),
        ('Consenso y consistencia', [
            ('e13', '13', 'Consenso: mayorías y quórums'),
            ('e14', '14', 'Raft: funcionamiento normal'),
            ('e15', '15', 'Raft: elección de líder'),
            ('e16', '16', 'Raft: restricción de elección y sincronización de logs'),
            ('e17', '17', 'Raft: persistencia y snapshots'),
            ('e18', '18', 'Consistencia eventual y linealizabilidad'),
            ('e19', '19', 'Lecturas linealizables en Raft'),
            ('e20', '20', 'ZooKeeper'),
        ]),
        ('Dynamo y relojes', [
            ('e21', '21', 'Dynamo: objetivos, anillo y replicación sin líder'),
            ('e22', '22', 'Tiempo, happens-before y relojes de Lamport'),
            ('e23', '23', 'Relojes vectoriales y reconciliación en Dynamo'),
            ('e24', '24', 'Dynamo: quórums, hinted handoff, Merkle trees y gossip'),
            ('e25', '25', 'DynamoDB (servicio cloud)'),
        ]),
        ('Transacciones', [
            ('e26', '26', 'Transacciones distribuidas: ACID, serializabilidad y locks'),
            ('e27', '27', 'Two-phase commit (2PC)'),
            ('e28', '28', 'Transacciones en DynamoDB'),
            ('e29', '29', 'Sagas'),
            ('e30', '30', 'Spanner: transacciones globales'),
            ('e31', '31', 'Spanner: TrueTime, start rule y commit wait'),
        ]),
        ('Cachés y mensajería', [
            ('e32', '32', 'Cachés: capacidad, ley de Little y throughput'),
            ('e33', '33', 'Memcache en Facebook: look-aside e invalidación'),
            ('e34', '34', 'Thundering herd y leases'),
            ('e35', '35', 'Mensajería: comunicación indirecta y modelos de integración'),
            ('e36', '36', 'SQS: visibility timeout y at-least-once'),
            ('e37', '37', 'SNS y Kafka'),
        ]),
        ('Streams y blockchain', [
            ('e38', '38', 'Procesamiento de streams: event time vs processing time'),
            ('e39', '39', 'Watermarks'),
            ('e40', '40', 'MillWheel: modelo, escalado y exactly-once'),
            ('e41', '41', 'Blockchain: consenso bizantino y Proof of Work'),
            ('e42', '42', 'Proof of Stake (Ethereum) y smart contracts'),
        ]),
        ('LLMs (clase invitada)', [
            ('e43', '43', 'LLMs I: cómo se sirve un modelo (vLLM / PagedAttention)'),
            ('e44', '44', 'LLMs II: entrenamiento distribuido'),
            ('e45', '45', 'LLMs III: clúster, flota de modelos y planificación de GPUs'),
        ]),
        ('Examen', [
            ('e46', '46', 'Finales resueltos (7 coloquios, dic-2025 a ago-2026)'),
        ]),
    ],
    "paleta_light": PALETA_LIGHT,
    "paleta_dark": PALETA_DARK,
}

CFG_ESPINA_REPASO = {
    "clave": "espina-repaso",
    "autores": ["echepereza"],
    "prefijo_ls": "sde-repaso",
    "titulo_tab": "Repaso final | Sistemas Distribuidos I (TA050, Espina)",
    "marca": "Sistemas Distribuidos",
    "nombre_corto": "Repaso Espina",
    "h1": "Repaso final de Sistemas Distribuidos I",
    "hero": ("El mínimo indispensable para el coloquio de la cátedra Espina: "
             "10 ítems de 1 punto, V/F siempre justificados. "
             '<a href="../">Abrir el apunte completo</a>.'),
    "descripcion": "Repaso final de Sistemas Distribuidos I (TA050, cátedra Espina, FIUBA)",
    "theme_color": "#7455d8",
    "favicon_hex": "7455d8",
    "boton_extra_href": "../",
    "boton_extra_texto": "Apunte completo",
    "grupos": [
        ('Repaso final', [
            ('er01', '01', 'RPC y semánticas de entrega'),
            ('er02', '02', 'MapReduce'),
            ('er03', '03', 'Replicación'),
            ('er04', '04', 'GFS'),
            ('er05', '05', 'Raft'),
            ('er06', '06', 'Linealizabilidad y ZooKeeper'),
            ('er07', '07', 'Dynamo y DynamoDB'),
            ('er08', '08', 'Relojes lógicos'),
            ('er09', '09', 'Transacciones y 2PC'),
            ('er10', '10', 'Spanner y TrueTime'),
            ('er11', '11', 'Cachés (Memcache en Facebook)'),
            ('er12', '12', 'Mensajería'),
            ('er13', '13', 'Data streams'),
            ('er14', '14', 'LLMs: servir y entrenar'),
            ('er15', 'M', 'Machete'),
        ]),
    ],
    "paleta_light": PALETA_LIGHT,
    "paleta_dark": PALETA_DARK,
}
