# ☀️ Sistema de Monitoramento de Placas Solares

[![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Status](https://img.shields.io/badge/Status-em%20desenvolvimento-F59E0B?style=for-the-badge)](#-status-do-projeto)

Projeto em Python criado para estudo e aprendizado sobre o monitoramento de placas solares.

> ⚡ Uma aplicação simples em linha de comando para acompanhar, no futuro, a geração de energia e as condições do ambiente.

---

## 🎯 Objetivos

- Monitorar a geração de energia das placas solares.
- Acompanhar temperatura e condições ambientais.
- Apoiar o uso eficiente de energia.
- Praticar organização de projetos Python.

---

## ✨ Funcionalidades atuais

| Recurso | Status |
| --- | :---: |
| Tela de boas-vindas | ✅ |
| Saudação por horário | ✅ |
| Menu interativo | ✅ |
| Informações sobre o projeto | ✅ |
| Leitura dos sensores | 🚧 |
| Histórico de monitoramento | 🚧 |

---

## 📁 Estrutura do projeto

```text
.
├── main.py                    # Ponto de entrada da aplicação
├── README.md                  # Documentação do projeto
├── monitoramento/
│   ├── __init__.py            # Pacote principal
│   ├── config.py              # Constantes do projeto
│   └── interface.py           # Interface e interação
└── tests/
    └── test_interface.py      # Testes da interface
```

---

## 🚀 Como executar

### Pré-requisitos

- Python 3 instalado.

### Passo a passo

1. Clone o repositório:

   ```bash
   git clone https://github.com/pa6344622-del/sistema-de-monitoramento-de-placas-solares-.git
   ```

2. Entre na pasta do projeto:

   ```bash
   cd sistema-de-monitoramento-de-placas-solares-
   ```

3. Execute a aplicação:

   ```bash
   python main.py
   ```

---

## 🧪 Como testar

Execute todos os testes com:

```bash
python -m unittest discover -s tests -v
```

---

## 📌 Status do projeto

O projeto está em fase inicial de desenvolvimento. A interface principal já está organizada e testada, enquanto os recursos de sensores e histórico serão implementados nas próximas versões.

---

## 👨‍💻 Autor

Desenvolvido por **Pedro Antônio de Almeida Lino**.

---

## 📄 Licença

Este projeto está disponível para fins de estudo e aprendizado.
