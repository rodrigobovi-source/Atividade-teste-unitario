import pytest
from imc import calcular_imc, classificar_imc


def test_calcular_imc_valor():
    assert calcular_imc(70, 1.75) == 22.86


def test_calcular_imc_arredonda():
    assert calcular_imc(68, 1.73) == 22.72


def test_calcular_imc_altura_zero_deve_gerar_erro():
    with pytest.raises(ValueError):
        calcular_imc(70, 0)


@pytest.mark.parametrize(
    "valor, esperado",
    [
        (17.9, "Abaixo do peso"),
        (22.0, "Peso normal"),
        (27.3, "Sobrepeso"),
        (33.0, "Obesidade grau I"),
        (37.0, "Obesidade grau II"),
        (45.0, "Obesidade grau III"),
    ],
)
def test_classificar_imc(valor, esperado):
    assert classificar_imc(valor) == esperado
