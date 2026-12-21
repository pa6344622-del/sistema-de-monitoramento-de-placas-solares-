# sistema-de-monitoramento-de-placas-solares-
projeto criado para estudo e para aprender usa o python em situaçoes de monitoramento de placas.
"""
Projeto de Monitoramento e Placas Solares
Mensagem de boas-vindas do projeto.
"""

from datetime import datetime

NOME_PROJETO = "Monitoramento de Placas Solares"
VERSAO = "1.0.0"
AUTOR = "Pedro Antônio de Almeida Lino"


def saudacao_por_horario():
    """Retorna a saudação de acordo com a hora do dia."""
    hora = datetime.now().hour
    if hora < 12:
        return "Bom dia"
    elif hora < 18:
        return "Boa tarde"
    return "Boa noite"


def exibir_boas_vindas():
    linha = "=" * 56
    print(linha)
    print(f"{saudacao_por_horario()}! Seja bem-vindo(a) ao projeto".center(56))
    print(NOME_PROJETO.upper().center(56))
    print(linha)
    print(f"Versão : {VERSAO}")
    print(f"Autor  : {AUTOR}")
    print(f"Data   : {datetime.now().strftime('%d/%m/%Y %H:%M')}")
    print(linha)
    print("Este projeto tem como objetivo:")
    print("  - Monitorar a geração de energia das placas solares")
    print("  - Acompanhar temperatura e condições do ambiente")
    print("  - Apoiar a economia e o uso eficiente de energia")
    print(linha)


def exibir_menu():
    print("O que deseja fazer?")
    print("  [1] Ver leitura atual dos sensores")
    print("  [2] Ver histórico de monitoramento")
    print("  [3] Sobre o projeto")
    print("  [0] Sair")


def main():
    exibir_boas_vindas()
    exibir_menu()

    # O menu aparece só uma vez. Se a opção for inválida,
    # pede apenas a opção de novo, sem repetir o menu.
    while True:
        opcao = input("\nEscolha uma opção: ").strip()

        if opcao == "1":
            print("\n[Em breve] Leitura dos sensores ainda não implementada.")
        elif opcao == "2":
            print("\n[Em breve] Histórico ainda não implementado.")
        elif opcao == "3":
            print(f"\n{NOME_PROJETO} v{VERSAO} - desenvolvido por {AUTOR}.")
        elif opcao == "0":
            print("\nObrigado por visitar o projeto. Até logo!")
        else:
            print("Opção inválida. Digite 0, 1, 2 ou 3.")
            continue
        break


if __name__ == "__main__":
    main()
