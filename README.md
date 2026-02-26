## 👨‍💻 Autor

[![GitHub](https://img.shields.io/badge/GitHub-LuizFilipe0207-181717?style=for-the-badge&logo=github)](https://github.com/LuizFilipe0207)

---

# 🌦️ Weather API — Monitoramento Climatico

Uma API REST desenvolvida em **Python** utilizando **FastAPI**, **SQLAlchemy** e **SQLite**, responsável por consumir dados climáticos de uma API externa, armazenar no banco de dados e disponibilizar histórico de consultas.

Este projeto simula uma aplicação backend real, aplicando conceitos modernos de arquitetura, organização de código e boas práticas utilizadas no mercado.

---

## 🎯 Visão Geral da Aplicação

A aplicação realiza o seguinte fluxo:

1. Recebe o nome da cidade via requisição HTTP
2. Consome uma API externa de clima
3. Trata e organiza os dados recebidos
4. Persiste as informações no banco SQLite
5. Retorna os dados ao cliente
6. Permite consultar o histórico das buscas realizadas

---

## 🏗️ Arquitetura do Projeto

O projeto segue uma arquitetura modular organizada por responsabilidade:

```
app/
 ├── main.py
 ├── database.py
 ├── models.py
 ├── schemas.py
 ├── crud.py
 └── weather_service.py
```

### Separação de responsabilidades:

- **Router Layer** → Recebe requisições HTTP
- **Service Layer** → Consome API externa
- **Data Layer (CRUD)** → Interage com banco
- **Model Layer** → Representação do banco

Esse padrão facilita manutenção, escalabilidade e testes.

---

## 🚀 Funcionalidades

- 🔎 Consulta de clima atual por cidade
- 💾 Persistência automática no banco de dados
- 📊 Histórico completo de consultas
- 📚 Documentação automática via Swagger
- 🧱 Estrutura modular escalável
- ⚠️ Tratamento básico de erros

---

## 🛠️ Tecnologias Utilizadas

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-D71F00?style=for-the-badge)
![SQLite](https://img.shields.io/badge/SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white)
![Uvicorn](https://img.shields.io/badge/Uvicorn-4B8BBE?style=for-the-badge)
![Requests](https://img.shields.io/badge/Requests-20232A?style=for-the-badge)

---

## 🌐 Endpoints da API

### 🔹 Buscar clima atual

```
GET /weather?city=NomeDaCidade
```

Exemplo:

```
/weather?city=Ouro Branco
```

Retorna:

- Cidade
- Temperatura
- Sensação térmica
- Umidade
- Descrição do clima
- Data da consulta

---



## 🧠 Conceitos Técnicos Aplicados

- Injeção de dependência com `Depends`
- ORM com SQLAlchemy
- Consumo de API externa com `requests`
- Serialização e validação com Pydantic
- Arquitetura modular
- Persistência com SQLite
- Separação entre regras de negócio e camada HTTP

---


## 🎯 Objetivo do Projeto

Este projeto foi desenvolvido para consolidar conhecimentos em:

- Desenvolvimento backend com Python
- Construção de APIs REST
- Integração com serviços externos
- Organização profissional de código
- Simulação de arquitetura utilizada em aplicações reais

---

