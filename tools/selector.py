#!/usr/bin/env python3
"""Descarga las notas de los modelos y arma las tablas de la skill. Solo usa la biblioteca estándar.

Uso: selector.py descargar | tablas | revisar | novedades
"""

from __future__ import annotations

import json
import os
import re
import subprocess
import sys
import urllib.request
from datetime import date
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
DATOS = RAIZ / "data"
SKILL = RAIZ / "skills" / "subagent-selector" / "SKILL.md"
INICIO, FIN = "<!-- tablas:inicio -->", "<!-- tablas:fin -->"

OPENROUTER = "https://openrouter.ai/api/v1/models"
MODELS_DEV = "https://models.dev/api.json"
ARTIFICIAL_ANALYSIS = "https://artificialanalysis.ai/api/v2/language/models/free"
LLAVE = "ARTIFICIAL_ANALYSIS_API_KEY"

NOTAS = {"codigo": "coding_agent_index", "general": "intelligence_index"}
OPCIONES_POR_PERFIL = 5


# --- Descarga ---------------------------------------------------------------

def pedir(url: str, cabeceras: dict[str, str] | None = None) -> dict:
    peticion = urllib.request.Request(url, headers={"User-Agent": "subagent-selector", **(cabeceras or {})})
    with urllib.request.urlopen(peticion, timeout=60) as respuesta:
        return json.load(respuesta)


def llave() -> str:
    """La del entorno o la del .env; vacía si no hay."""
    if os.environ.get(LLAVE):
        return os.environ[LLAVE]
    env = RAIZ / ".env"
    for linea in env.read_text(encoding="utf-8").splitlines() if env.exists() else ():
        nombre, _, valor = linea.partition("=")
        if nombre.strip() == LLAVE:
            return valor.strip().strip("\"'")
    return ""


def pedir_artificial_analysis(clave: str) -> list[dict]:
    filas, pagina = [], 1
    while True:
        cuerpo = pedir(f"{ARTIFICIAL_ANALYSIS}?page={pagina}", {"x-api-key": clave})
        filas += cuerpo["data"]
        if not cuerpo["pagination"]["has_more"]:
            return filas
        pagina += 1


def descargar() -> None:
    """Baja todo antes de escribir: un fallo deja la descarga anterior entera."""
    nuevos = {"openrouter": pedir(OPENROUTER)["data"], "models_dev": pedir(MODELS_DEV)}
    clave = llave()
    if clave:
        nuevos["artificial_analysis"] = pedir_artificial_analysis(clave)
    else:
        print(f"sin {LLAVE}: quedan fuera el costo por tarea y la velocidad")
    nuevos["fecha"] = date.today().isoformat()
    DATOS.mkdir(exist_ok=True)
    (DATOS / "artificial_analysis.json").unlink(missing_ok=True)
    for nombre, contenido in nuevos.items():
        (DATOS / f"{nombre}.json").write_text(json.dumps(contenido, ensure_ascii=False), encoding="utf-8")
    print(f"descargado en {DATOS}: {', '.join(nuevos)}")


# --- Fichas -----------------------------------------------------------------

def leer(ruta: Path) -> object:
    return json.loads(ruta.read_text(encoding="utf-8"))


def simple(nombre: str) -> str:
    """«Z.ai: GLM 5.3 (free)» y «GLM-5.3 (Max)» quedan iguales: glm5.3."""
    sin_parentesis = re.sub(r"\([^)]*\)", "", nombre.split(": ")[-1])
    return re.sub(r"[^a-z0-9.]", "", sin_parentesis.lower())


def mejor_variante(filas: list[dict], nombre: str) -> dict:
    """La variante de mejor nota de un modelo: Artificial Analysis publica una fila por esfuerzo."""
    def nota(fila: dict) -> float:
        return fila["evaluations"].get("artificial_analysis_intelligence_index") or -1
    return max((f for f in filas if simple(f["name"]) == simple(nombre)), key=nota, default={})


def fichas(acceso: dict, openrouter: list[dict], models_dev: dict, aa: list[dict]) -> list[dict]:
    """Une cada modelo de acceso.json con sus notas y su metadata. Un dato que falta es None, nunca 0."""
    por_id = {m["id"]: m for m in openrouter}
    resultado = []
    for modelo in acceso["modelos"]:
        proveedor, _, clave = modelo["models_dev"].partition("/")
        ficha = models_dev.get(proveedor, {}).get("models", {}).get(clave)
        externo = por_id.get(modelo["openrouter"])
        if ficha is None or externo is None:
            fuente = "models_dev" if ficha is None else "openrouter"
            raise SystemExit(f"{modelo['modelo']}: {fuente} ya no tiene «{modelo[fuente]}»; corrige config/acceso.json")
        indices = (externo.get("benchmarks") or {}).get("artificial_analysis") or {}
        variante = mejor_variante(aa, externo["name"])
        arnes = acceso["arneses"][modelo["arnes"]]
        resultado.append({
            **modelo,
            "cobro": modelo.get("cobro", arnes["cobro"]),
            "notas": {k: indices.get(campo) for k, campo in NOTAS.items()},
            "precio": ficha["cost"]["output"],
            "contexto": ficha["limit"]["context"],
            "entrada": ficha["modalities"]["input"],
            "por_tarea": ((variante.get("artificial_analysis_intelligence_index_cost") or {})
                          .get("cost_per_task") or {}).get("total_cost"),
            "velocidad": (variante.get("performance_v3") or {}).get("mean_output_tokens_per_second"),
        })
    return resultado


# --- Selección --------------------------------------------------------------

def costo(ficha: dict, por_tarea: bool) -> float:
    """0 si es gratis; si no, el costo por tarea o el precio de salida."""
    if ficha["cobro"] == "gratis":
        return 0
    return ficha["por_tarea"] if por_tarea else ficha["precio"]


def elegir(perfil: dict, todas: list[dict]) -> tuple[list[dict], list[dict]]:
    """Las opciones en orden, con las que solo avala el uso propio al final, y aparte las que se pagan por API."""
    nota = perfil["nota"]
    # El costo por tarea solo sirve para ordenar si lo tienen todos los que cuestan: no se mezcla con precios.
    por_tarea = all(f["por_tarea"] is not None for f in todas if f["cobro"] != "gratis")
    aptas = [f for f in todas if perfil.get("requiere", "text") in f["entrada"]]
    miden = [f for f in aptas if f["notas"][nota] is not None and f["notas"][nota] >= perfil["minimo"]]
    if perfil["orden"] == "calidad":
        miden.sort(key=lambda f: (-f["notas"][nota], costo(f, por_tarea)))
    else:
        miden.sort(key=lambda f: (costo(f, por_tarea), -f["notas"][nota]))
    por_uso = [f for f in aptas if perfil["id"] in f.get("por_uso", ()) and f not in miden]
    sin_api = [f for f in miden if f["cobro"] != "api"]
    return sin_api[:OPCIONES_POR_PERFIL - len(por_uso)] + por_uso, [f for f in miden if f["cobro"] == "api"]


# --- Tablas -----------------------------------------------------------------

def corto(ficha: dict) -> str:
    return f"`{ficha['modelo']}`" + (" ⚠" if ficha.get("cuidado") else "")


def tabla(titulos: list[str], filas: list[list[str]]) -> str:
    lineas = [titulos, ["---"] * len(titulos), *filas]
    return "\n".join("| " + " | ".join(fila) + " |" for fila in lineas)


def tablas(acceso: dict, perfiles: dict, todas: list[dict], fecha: str) -> str:
    raya = "—"
    eleccion = []
    for perfil in perfiles["perfiles"]:
        opciones, por_api = ([corto(f) for f in grupo] for grupo in elegir(perfil, todas))
        if not opciones:
            raise SystemExit(f"perfil {perfil['id']}: ningún modelo alcanza {perfil['minimo']}; revisa config/perfiles.json")
        eleccion.append([f"**{perfil['nombre']}**: {perfil['para']}", opciones[0],
                         ", ".join(opciones[1:]) or raya, por_api[0] if por_api else raya,
                         f"`{perfil['esfuerzo']}`"])

    con_aa = any(f["por_tarea"] is not None for f in todas)
    catalogo = []
    orden = sorted(todas, key=lambda f: (-(f["notas"]["codigo"] or 0), -(f["notas"]["general"] or 0)))
    for f in orden:
        arnes = acceso["arneses"][f["arnes"]]
        fila = [corto(f), f"`{f['arnes']}`", f"{f['notas']['codigo'] or raya}", f"{f['notas']['general'] or raya}",
                "gratis" if f["cobro"] == "gratis" else f"{f['cobro']} ({f['precio']:g})"]
        if con_aa:
            fila += [f"{f['por_tarea']:.2f}" if f["por_tarea"] is not None else raya,
                     f"{f['velocidad']:.0f}" if f["velocidad"] is not None else raya]
        esfuerzos = f"`{arnes['opcion']}`: {', '.join(f['esfuerzos'])}" if f["esfuerzos"] else raya
        catalogo.append(fila + [f"{f['contexto'] // 1000}K", "sí" if "image" in f["entrada"] else "no",
                                esfuerzos, f["datos"], f.get("nota", "")])
    titulos = ["Modelo", "Arnés", "Código", "General", "Cobro"] + (["USD por tarea", "Tokens/s"] if con_aa else [])
    titulos += ["Contexto", "Imágenes", "Esfuerzo", "Datos", "Notas"]

    return "\n\n".join([
        f"Datos del {fecha}. Notas: [Artificial Analysis](https://artificialanalysis.ai), por OpenRouter; "
        "la selección es propia y Artificial Analysis no la respalda.",
        "### Elección por tarea",
        tabla(["Perfil", "Primera opción", "Alternativas, en orden", "Solo con permiso (API)", "Esfuerzo"], eleccion),
        "### Modelos disponibles",
        tabla(titulos, catalogo),
    ])


def con_tablas(texto: str, nuevas: str) -> str:
    antes, resto = texto.split(INICIO)
    return f"{antes}{INICIO}\n{nuevas}\n{FIN}{resto.split(FIN)[1]}"


def armar() -> str:
    if not (DATOS / "fecha.json").exists():
        raise SystemExit("no hay datos: corre antes `make descargar`")
    acceso, perfiles = leer(RAIZ / "config" / "acceso.json"), leer(RAIZ / "config" / "perfiles.json")
    aa = DATOS / "artificial_analysis.json"
    todas = fichas(acceso, leer(DATOS / "openrouter.json"), leer(DATOS / "models_dev.json"),
                   leer(aa) if aa.exists() else [])
    return con_tablas(SKILL.read_text(encoding="utf-8"), tablas(acceso, perfiles, todas, leer(DATOS / "fecha.json")))


def novedades() -> None:
    """Los gratuitos de OpenCode Zen que faltan o sobran en acceso.json. Los otros arneses se miran en T3 Code."""
    salida = subprocess.run(["opencode", "models"], capture_output=True, text=True, check=True).stdout.split()
    gratis = {m for m in salida if m.startswith("opencode/")}
    acceso = leer(RAIZ / "config" / "acceso.json")
    mios = {m["modelo"] for m in acceso["modelos"] if m["modelo"].startswith("opencode/")}
    excluidos = " ".join(acceso["excluidos"])
    print("nuevos:", ", ".join(sorted(m for m in gratis - mios if m not in excluidos)) or "ninguno")
    print("retirados:", ", ".join(sorted(mios - gratis)) or "ninguno")


def main() -> None:
    orden = sys.argv[1] if len(sys.argv) == 2 else ""
    if orden == "descargar":
        descargar()
    elif orden == "tablas":
        SKILL.write_text(armar(), encoding="utf-8")
        print(f"tablas al día en {SKILL}")
    elif orden == "revisar":
        if armar() != SKILL.read_text(encoding="utf-8"):
            raise SystemExit("las tablas de la skill no salen de config/ y data/: corre `make tablas`")
        print("tablas al día")
    elif orden == "novedades":
        novedades()
    else:
        raise SystemExit(__doc__)


if __name__ == "__main__":
    main()
