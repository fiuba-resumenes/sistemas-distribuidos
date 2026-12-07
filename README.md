# Apuntes de Sistemas Distribuidos (FIUBA)

**Se lee en https://fiuba-resumenes.github.io/sistemas-distribuidos/**

La materia tiene apuntes de dos cátedras. Se elige cuál leer desde la
portada (https://fiuba-resumenes.github.io): la tarjeta de Sistemas
Distribuidos abre las dos opciones.

| cátedra | apunte | segunda página | fragmentos |
|---|---|---|---|
| Roca (75.74) | `roca/` | `roca/resumen/` | `fuentes/sintesis/`, `fuentes/resumen/` |
| Espina (TA050) | `espina/` | `espina/repaso/` | `fuentes/espina/apunte/`, `fuentes/espina/repaso/` |

Cada página tiene su propia config en `fuentes/materia.py` (`CFG`,
`CFG_RESUMEN`, `CFG_ESPINA`, `CFG_ESPINA_REPASO`), su propio estado en
localStorage y su propio service worker.

La raíz no la arma el motor: `index.html` es el selector de cátedra (el mismo
que abre la tarjeta de la portada) y las rutas viejas de Roca siguen
funcionando. `/sistemas-distribuidos/#capitulo` (y `?buscar=`) redirige a
`roca/` conservando el ancla, y `resumen/` redirige a `roca/resumen/`. El
`sw.js` de la raíz y el de `resumen/` reemplazan a los service workers viejos
del apunte de Roca: borran sus caches (`distribuidos-*`) y se desregistran,
para que quien tenía la PWA instalada no quede pegado a la versión vieja. No
recargan las pestañas: eso pisaba la navegación que el usuario ya había
empezado. Las notas y los resaltados no se pierden: viven en
localStorage del dominio, con el mismo prefijo (`sd`, `sd-resumen`).

Lo que sigue describe el apunte de Roca. El de Espina usa el mismo motor y
el mismo vocabulario; sus imágenes viven en `fuentes/espina/apunte/attachments/`.

`roca/index.html` es el apunte completo. `roca/resumen/index.html` es una segunda
presentación autocontenida, organizada por conceptos y con mayor densidad.
Los dos son instalables (PWA, funcionan offline) y también se abren con
doble clic.

Parte de la plataforma [fiuba-resumenes](https://github.com/fiuba-resumenes):
armado con el motor compartido
([fiuba-resumenes/motor](https://github.com/fiuba-resumenes/motor)), del que
depende una versión fija (ver `requirements.txt`).

## Cómo se construye

El contenido vive partido en fragmentos, uno por unidad. Nunca se edita
`roca/index.html` ni `roca/resumen/index.html` a mano: se edita el fragmento y se
reconstruye.

```
fuentes/sintesis/uNN.html          contenido de cada unidad (17)
fuentes/sintesis/autoev-a|b|c.html partes de la autoevaluación
fuentes/sintesis/autoev.html       generado, no editar a mano
fuentes/sintesis/glosario.html     generado, no editar a mano
fuentes/resumen/rNN.html           capítulos del resumen conceptual
fuentes/materia.py                 identidad, paleta y agrupación (CFG, CFG_RESUMEN)
```

```bash
pip install -r requirements.txt
python3 -m motor_apuntes.lint_fragmentos \
  fuentes/sintesis/u*.html \
  fuentes/sintesis/autoev-a.html fuentes/sintesis/autoev-b.html fuentes/sintesis/autoev-c.html \
  fuentes/resumen/r*.html
python3 armar.py
```

`armar.py` regenera primero `autoev.html` (une `autoev-a/b/c`, avisa de
preguntas posiblemente duplicadas) y `glosario.html` (uno por cada `.def` del
apunte, no se escribe a mano), y arma las dos páginas
(`motor_apuntes.armar.construir()`, una vez por cada una). Valida ids
únicos, anclas y tokens CSS al terminar, y devuelve código de salida
distinto de cero si algo falla. El CI hace lo mismo y falla si el output
commiteado no coincide con lo que arma `armar.py`.

Íconos PNG de las dos PWA (una vez, o si cambia `favicon_hex`; requiere
ImageMagick): `python3 gen_iconos.py`.

## Sobre el diseño

El shell (CSS y JS: sidebar con búsqueda, checkboxes de tema preparado,
resaltador de texto en cuatro colores, panel de notas en Markdown, barra de
progreso de lectura, tema claro y oscuro, exportación a PDF, sincronización
entre dispositivos) es el mismo que usan todas las materias de la
plataforma, vía `motor_apuntes`.

**La paleta es propia.** Lavanda (`#7455d8` en claro, `#c0a5fb` en oscuro),
para que esta materia se distinga de un vistazo de las demás. Se declara en
`fuentes/materia.py` (`PALETA_LIGHT`/`PALETA_DARK`) y no se toca al migrar de
motor: es la identidad que ya conocen los lectores.

Los secundarios se eligieron para no competir con el lavanda: intuiciones en
azul petróleo, ejemplos en verde, avisos en ámbar y "tomado en finales" en
magenta.

Contrastes verificados contra WCAG AA (4.5:1) en los dos temas.

## Vocabulario de contenido

Está documentado en el
[contrato del motor](https://github.com/fiuba-resumenes/motor/blob/main/motor_apuntes/contrato-fragmento.md).
En los fragmentos se escriben las clases propias (`def`, `idea`, `ej`,
`warn`, `examen`) y `armar.py` las traduce a los callouts del shell:

| en el fragmento | en el HTML final | se ve como |
|---|---|---|
| `div.def` | `div.callout` | definición formal, color de acento |
| `div.idea` | `div.callout.blue` | intuición |
| `div.ej` | `div.callout.example` | ejemplo |
| `div.warn` | `div.callout.warning` | error común |
| `div.examen` | `div.callout.exam` | tomado en finales |
| `details.mas` / `details.preg` | `details` + `div.details-body` | desplegable |

## Trazabilidad

- `AUDITORIA-FIGURAS.md`: qué contenido visual de las diapositivas no había
  llegado al apunte, cuánto se cerró y los errores de contenido que
  aparecieron en el camino. Los reportes por unidad, en
  `fuentes/auditoria-figuras/`.
- `fuentes/manifiesto.json`: qué fuentes alimentaron cada unidad.
- `plan.md`: mapeo de unidades a clases, videos y bibliografía.
- `DIFF-vs-apunte-viejo.md`: comparación contra el apunte anterior y
  resultado de la auditoría contra los 12 finales, con los 15 defectos
  corregidos.

Las fuentes de terceros que alimentaron el apunte (diapositivas de la
cátedra, bibliografía, finales transcriptos y la clase en Notion) quedan
fuera del repo, en `.gitignore`: el apunte las cita y las sintetiza, pero no
las redistribuye. Los scripts las esperan en `fuentes/diapositivas/`,
`fuentes/bibliografia/`, `fuentes/repo/` y `fuentes/notion/` si se quiere
rehacer el trabajo desde cero, aunque para reconstruir el HTML alcanza con
los fragmentos versionados.

## Autores

flopeztancredi.
