"""fbsa — Bird Swarm Algorithm com adaptação fuzzy (Mamdani) de parâmetros.

Projeto integrado de Lógica Fuzzy e Metaheurísticas.
Autores: Edgar Klewert da Costa Araújo e Adler Augustus de Castro Mota.
Artigo de referência: Melin et al., Soft Computing 26, 9497–9514 (2022).
"""
from .fuzzy import MamdaniFIS, Variavel, trimf
from .sistemas import (C1, C2, DIV, EST, ITER, TERMOS, consequentes_estendido,
                       fis_estendido, fis_original)
from .benchmarks import funcao_cec2017
from .bsa import bsa, diversidade
from .controladores import ControladorFixo, ControladorFuzzy
