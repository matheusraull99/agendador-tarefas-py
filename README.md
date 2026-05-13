# Agendador de Tarefas

> 🟡 Pleno — Jobs agendados com APScheduler + API de monitoramento em FastAPI

## Diagrama

```mermaid
flowchart TD
    A([FastAPI startup]) --> B[BackgroundScheduler.start]
    B --> C[heartbeat a cada 30s]
    B --> D[limpeza_cache a cada 5min]
    B --> E[relatorio_diario às 08:00]
    C & D & E --> F[Registrar histórico]
    G([GET /jobs]) --> H[Listar jobs e próxima execução]
    I([POST /jobs/id/run]) --> J[Executar imediatamente]
```

## Tecnologias

- Python 3.11+
- APScheduler
- FastAPI
- Uvicorn

## Como usar

```bash
pip install -r requirements.txt
uvicorn main:app --reload
# Docs: http://localhost:8000/docs
```

## Estrutura

```
agendador-tarefas-py/
├── main.py
├── jobs.py
└── requirements.txt
```
