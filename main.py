from apscheduler.schedulers.background import BackgroundScheduler
from fastapi import FastAPI
from jobs import relatorio_diario, limpeza_cache, heartbeat, historico
import atexit

app = FastAPI(title="Agendador de Tarefas")
scheduler = BackgroundScheduler()

scheduler.add_job(heartbeat,      "interval", seconds=30,  id="heartbeat")
scheduler.add_job(limpeza_cache,  "interval", minutes=5,   id="limpeza_cache")
scheduler.add_job(relatorio_diario,"cron",    hour=8, minute=0, id="relatorio_diario")
scheduler.start()
atexit.register(scheduler.shutdown)

@app.get("/jobs", tags=["Scheduler"])
def listar_jobs():
    return [{"id":j.id,"proxima_execucao":str(j.next_run_time),"trigger":str(j.trigger)}
            for j in scheduler.get_jobs()]

@app.get("/historico", tags=["Scheduler"])
def ver_historico(): return historico[-50:]

@app.post("/jobs/{job_id}/run", tags=["Scheduler"])
def executar_agora(job_id: str):
    job = scheduler.get_job(job_id)
    if not job: return {"error":"Job não encontrado"}
    scheduler.get_job(job_id).func()
    return {"status":"executado","job":job_id}

@app.get("/", tags=["Health"])
def root(): return {"status":"ok","jobs_ativos":len(scheduler.get_jobs())}
