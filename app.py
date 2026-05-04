
from colorama import init, Fore, Style

init(autoreset=True)

situacoes = [
    "Muito baixo (crítico)",
    "Baixo",
    "Médio",
    "Alto",
    "Muito alto (alerta)"
]


def obter_cor(nivel):
    if nivel == 1:
        return Fore.RED
    elif nivel == 2:
        return Fore.YELLOW
    elif nivel == 3:
        return Fore.GREEN
    elif nivel == 4:
        return Fore.CYAN
    elif nivel == 5:
        return Fore.BLUE


def exibir_status(nivel):
    cor = obter_cor(nivel)
    situacao = situacoes[nivel - 1]
    print(cor + f"Nível {nivel}: {situacao}")


for nivel_atual in range(1, 6):
    exibir_status(nivel_atual)

print(Style.RESET_ALL)