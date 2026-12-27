# -*- coding: utf-8 -*-
"""Testes unitários para o módulo ``solution``.

Os testes utilizam o framework ``pytest`` e verificam o
comportamento das funções ``soma`` e ``multiplica`` definidas
em ``solution.py``.
"""

import pytest
from solution import soma, multiplica


def test_soma_positivos():
    """Verifica a soma de números positivos e decimais."""
    assert soma(2, 3) == 5
    assert soma(0.5, 1.5) == 2.0


def test_soma_negativos():
    """Verifica a soma quando há números negativos."""
    assert soma(-1, -2) == -3
    assert soma(-5.5, 2.5) == -3.0


def test_multiplica_varios():
    """Verifica a multiplicação em diferentes cenários."""
    assert multiplica(3, 4) == 12
    assert multiplica(-2, 5) == -10
    assert multiplica(0, 100) == 0
