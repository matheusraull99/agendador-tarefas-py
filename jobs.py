from datetime import datetime
import random

historico: list[dict] = []

def relatorio_diario():
    msg = f"[{datetime.now():%H:%M:%S}] Relatório diário gerado — {random.randint(100,999)} registros"
    print(msg); historico.append({"job":"relatorio_diario","msg":msg,"ts":datetime.now().isoformat()})

def limpeza_cache():
    msg = f"[{datetime.now():%H:%M:%S}] Cache limpo — {random.randint(10,50)} entradas removidas"
    print(msg); historico.append({"job":"limpeza_cache","msg":msg,"ts":datetime.now().isoformat()})

def heartbeat():
    msg = f"[{datetime.now():%H:%M:%S}] ♥ Heartbeat OK"
    print(msg); historico.append({"job":"heartbeat","msg":msg,"ts":datetime.now().isoformat()})
