#!/usr/bin/env python3
"""Arma este apunte. Uso: python3 armar.py

Cuatro salidas independientes sobre el mismo motor, dos por catedra:
Roca (fuentes/sintesis/ -> roca/, fuentes/resumen/ -> roca/resumen/) y
Espina (fuentes/espina/apunte/ -> espina/, fuentes/espina/repaso/ ->
espina/repaso/). La raiz (index.html, sw.js, resumen/) no la arma el motor:
es el selector de catedra y las redirecciones de las URLs viejas. autoev.html y glosario.html se regeneran primero: son puros
derivados de otros fragmentos versionados, sin fuente externa.
"""
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent
sys.path.insert(0, str(RAIZ / "fuentes"))

from motor_apuntes.armar import construir
import armar_autoevaluacion
import armar_glosario
from materia import CFG, CFG_RESUMEN, CFG_ESPINA, CFG_ESPINA_REPASO

if __name__ == "__main__":
    rc = armar_autoevaluacion.main()
    rc = max(rc, armar_glosario.main())
    rc = max(rc, construir(CFG, frag_dir=RAIZ / "fuentes" / "sintesis", out_dir=RAIZ / "roca"))
    rc = max(rc, construir(CFG_RESUMEN, frag_dir=RAIZ / "fuentes" / "resumen",
                            out_dir=RAIZ / "roca" / "resumen"))
    rc = max(rc, construir(CFG_ESPINA, frag_dir=RAIZ / "fuentes" / "espina" / "apunte",
                            out_dir=RAIZ / "espina"))
    rc = max(rc, construir(CFG_ESPINA_REPASO, frag_dir=RAIZ / "fuentes" / "espina" / "repaso",
                            out_dir=RAIZ / "espina" / "repaso"))
    sys.exit(rc)
