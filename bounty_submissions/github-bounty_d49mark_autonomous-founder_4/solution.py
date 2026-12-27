# -*- coding: utf-8 -*-
"""
Módulo de exemplo para demonstração de testes com pytest.

Este módulo contém funções simples que podem ser utilizadas
por outros módulos ou pelos testes unitários. As funções
estão documentadas em português brasileiro.
"""


def soma(a: int | float, b: int | float) -> int | float:
    """Retorna a soma de ``a`` e ``b``.

    Parameters
    ----------
    a : int ou float
        Primeiro operando.
    b : int ou float
        Segundo operando.

    Returns
    -------
    int ou float
        Resultado da adição.
    """
    return a + b


def multiplica(a: int | float, b: int | float) -> int | float:
    """Retorna o produto de ``a`` e ``b``.

    Parameters
    ----------
    a : int ou float
        Primeiro fator.
    b : int ou float
        Segundo fator.

    Returns
    -------
    int ou float
        Resultado da multiplicação.
    """
    return a * b
