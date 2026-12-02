"""Borde de fondo de los subtítulos: sigue al fondo de la escena (#6).

`EscenaEstudio.sub_borde` (por defecto `FONDO`) es el color del trazo de fondo
que `_subtitulos` dibuja detrás de las letras. Una escena con fondo propio
(p. ej. azul oscuro) lo cambia para que el borde no se vea como un halo negro.
"""
from types import SimpleNamespace

import numpy as np
from manim import ManimColor

from nucleo import FONDO, EscenaEstudio


def _falsa_escena(sub_borde):
    beats = [{"palabras": [{"w": "hola", "t": 0.0, "d": 0.5},
                           {"w": "mundo", "t": 0.5, "d": 0.5}], "claves": {}}]
    return SimpleNamespace(g=SimpleNamespace(beats=beats), sub_y=1.15, sub_borde=sub_borde)


def _colores_borde(sub):
    """Color RGB del trazo de fondo de cada texto de subtítulo, en 0-255."""
    colores = []
    for txt in sub.submobjects:
        for sm in txt.family_members_with_points():
            if sm.background_stroke_width > 0 and len(sm.background_stroke_rgbas):
                colores.append(sm.background_stroke_rgbas[0, :3] * 255)
    return colores


def s_borde_por_defecto_es_fondo():
    assert EscenaEstudio.sub_borde == FONDO, EscenaEstudio.sub_borde


def s_subtitulos_usan_fondo_por_defecto():
    sub = EscenaEstudio._subtitulos(_falsa_escena(FONDO))
    assert sub.submobjects, "no se generó ningún subtítulo"
    esperado = np.array(ManimColor(FONDO).to_rgb()) * 255
    for c in _colores_borde(sub):
        assert np.allclose(c, esperado, atol=1), c


def s_subtitulos_siguen_el_borde_de_la_escena():
    azul = "#001133"
    sub = EscenaEstudio._subtitulos(_falsa_escena(azul))
    assert sub.submobjects, "no se generó ningún subtítulo"
    esperado = np.array(ManimColor(azul).to_rgb()) * 255
    colores = _colores_borde(sub)
    assert colores, "ningún subtítulo tiene trazo de fondo"
    for c in colores:
        assert np.allclose(c, esperado, atol=1), c


PRUEBAS = [(n, f) for n, f in globals().items() if n.startswith("s_") and callable(f)]
