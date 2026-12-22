"""Las reglas de selección y la unión de fuentes, sin red."""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import selector


def ficha(modelo, codigo, precio=10, cobro="cuota", **otros):
    return {"modelo": modelo, "notas": {"codigo": codigo, "general": None}, "precio": precio, "cobro": cobro,
            "por_tarea": None, "entrada": ["text"], **otros}


def perfil(**otros):
    return {"id": "p", "nota": "codigo", "minimo": 45, "orden": "economia", **otros}


def nombres(elegidas, grupo=0):
    """Los de las opciones (0) o los de API (1)."""
    return [f["modelo"] for f in elegidas[grupo]]


class Elegir(unittest.TestCase):
    def test_economia_pone_lo_gratis_primero_y_a_igual_costo_la_mejor_nota(self):
        todas = [ficha("caro", 60, 20), ficha("barato", 50, 5), ficha("gratis", 46, cobro="gratis"), ficha("igual", 55, 5)]
        self.assertEqual(nombres(selector.elegir(perfil(), todas)), ["gratis", "igual", "barato", "caro"])

    def test_calidad_ordena_por_nota(self):
        todas = [ficha("barato", 50, 5), ficha("caro", 60, 20)]
        self.assertEqual(nombres(selector.elegir(perfil(orden="calidad"), todas)), ["caro", "barato"])

    def test_lo_que_se_paga_por_api_va_aparte_aunque_sea_mejor_o_mas_barato(self):
        todas = [ficha("cuota", 50, 5), ficha("api", 90, 1, cobro="api"), ficha("api floja", 10, 1, cobro="api")]
        for orden in ("economia", "calidad"):
            elegidas = selector.elegir(perfil(orden=orden), todas)
            self.assertEqual((nombres(elegidas), nombres(elegidas, 1)), (["cuota"], ["api"]))

    def test_bajo_el_minimo_o_sin_nota_queda_fuera_salvo_por_uso(self):
        todas = [ficha("justo", 45), ficha("bajo", 44), ficha("sin nota", None), ficha("probado", None, por_uso=["p"])]
        self.assertEqual(nombres(selector.elegir(perfil(), todas)), ["justo", "probado"])

    def test_requiere_filtra_por_tipo_de_entrada(self):
        todas = [ficha("texto", 60), ficha("vision", 50, entrada=["text", "image"])]
        self.assertEqual(nombres(selector.elegir(perfil(requiere="image"), todas)), ["vision"])

    def test_el_costo_por_tarea_ordena_solo_si_lo_tienen_todos_los_de_cuota(self):
        a, b = ficha("a", 50, precio=5, por_tarea=9), ficha("b", 50, precio=8, por_tarea=1)
        self.assertEqual(nombres(selector.elegir(perfil(), [a, b])), ["b", "a"])
        b["por_tarea"] = None
        self.assertEqual(nombres(selector.elegir(perfil(), [a, b])), ["a", "b"])


class Fuentes(unittest.TestCase):
    ACCESO = {"arneses": {"x": {"cobro": "cuota"}},
              "modelos": [{"arnes": "x", "modelo": "glm", "openrouter": "z-ai/glm-5.3", "models_dev": "z/glm"}]}
    MODELS_DEV = {"z": {"models": {"glm": {"cost": {"output": 4}, "limit": {"context": 1000},
                                           "modalities": {"input": ["text"]}}}}}

    @staticmethod
    def variante(nombre, nota, costo):
        return {"name": nombre, "evaluations": {"artificial_analysis_intelligence_index": nota},
                "artificial_analysis_intelligence_index_cost": {"cost_per_task": {"total_cost": costo}},
                "performance_v3": None}

    def test_une_las_fuentes_y_toma_la_variante_de_mejor_nota(self):
        openrouter = [{"id": "z-ai/glm-5.3", "name": "Z.ai: GLM 5.3",
                       "benchmarks": {"artificial_analysis": {"coding_agent_index": 40, "intelligence_index": None}}}]
        aa = [self.variante("GLM-5.3 (Low)", 20, 1), self.variante("GLM-5.3 (Max)", 32, 5.01),
              self.variante("GLM-5.3-Flash (Max)", 99, 7)]
        (unida,) = selector.fichas(self.ACCESO, openrouter, self.MODELS_DEV, aa)
        self.assertEqual((unida["notas"], unida["por_tarea"], unida["velocidad"]),
                         ({"codigo": 40, "general": None}, 5.01, None))

    def test_un_modelo_retirado_de_una_fuente_detiene_y_dice_cual(self):
        with self.assertRaisesRegex(SystemExit, "openrouter ya no tiene «z-ai/glm-5.3»"):
            selector.fichas(self.ACCESO, [], self.MODELS_DEV, [])


class Tablas(unittest.TestCase):
    def test_reemplaza_solo_el_bloque_marcado(self):
        texto = f"antes\n{selector.INICIO}\nviejo\n{selector.FIN}\ndespués\n"
        self.assertEqual(selector.con_tablas(texto, "nuevo"),
                         f"antes\n{selector.INICIO}\nnuevo\n{selector.FIN}\ndespués\n")


if __name__ == "__main__":
    unittest.main()
