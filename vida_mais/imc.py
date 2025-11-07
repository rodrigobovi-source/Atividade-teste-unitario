"""Módulo com funções para calcular e classificar o IMC."""
from typing import Union


def arredondar(valor: float, casas: int = 2) -> float:
    """Arredonda um valor para o número de casas decimais desejado."""
    return round(float(valor), casas)


def calcular_imc(peso: Union[int, float], altura: Union[int, float]) -> float:
    """Calcula o IMC dado peso (kg) e altura (m)."""
    peso = float(peso)
    altura = float(altura)

    if altura <= 0:
        raise ValueError("Altura deve ser maior que zero.")

    imc = peso / (altura ** 2)
    return arredondar(imc, 2)


def classificar_imc(imc: Union[int, float]) -> str:
    """Classifica o IMC segundo faixas comumente usadas."""
    imc = float(imc)

    if imc < 18.5:
        return "Abaixo do peso"
    if 18.5 <= imc <= 24.9:
        return "Peso normal"
    if 25.0 <= imc <= 29.9:
        return "Sobrepeso"
    if 30.0 <= imc <= 34.9:
        return "Obesidade grau I"
    if 35.0 <= imc <= 39.9:
        return "Obesidade grau II"
    return "Obesidade grau III"
