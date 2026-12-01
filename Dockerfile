# Basis Image für python
FROM python:3.14-slim

ENV GIT_PYTHON_REFRESH=quiet MLFLOW_DISABLE_TELEMETRY=true PYTHONUNBUFFERED=1

# Anlegen des Arbeitsverzeichnisses
WORKDIR /work

# requirements aus dem aktuellen Host Ordner in das Image kopieren
COPY requirements.txt .

# im image die python Abhänigkeiten installieren
# --no-cache-dir: legt keine Cache für die python-Pakete an, da wir diesen nicht weiter verwenden werden in dem image 
RUN pip install --no-cache-dir -r requirements.txt 

# Anlegen eines Benutzers "trainer" mit home Verzeichnis (warum home Verzeichnis?)
RUN useradd --create-home trainer

# zum Benutzer "trainer" wechseln
USER trainer

COPY --chown=trainer ./pipeline.py .

# legt das Start-Command des Images für die Ausführung des Containers
CMD ["python", "pipeline.py"] 