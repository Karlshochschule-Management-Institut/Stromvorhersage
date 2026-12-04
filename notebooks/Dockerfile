# Basis Image für python
FROM python:3.14-slim

# Anlegen des Arbeitsverzeichnisses
WORKDIR /work

# Port 8888 nach außen Freigeben
EXPOSE 8888

# requirements aus dem aktuellen Host Ordner in das Image kopieren
COPY requirements.txt .

# im image die python Abhänigkeiten installieren
# --no-cache-dir: legt keine Cache für die python-Pakete an, da wir diesen nicht weiter verwenden werden in dem image 
RUN pip install --no-cache-dir -r requirements.txt 

# Anlegen eines Benutzers "trainer" mit home Verzeichnis (warum home Verzeichnis?)
RUN useradd --create-home trainer

# zum Benutzer "trainer" wechseln
USER trainer

# aktuell nicht kopieren, da wir den notebooks ordner in den container einhängen
# Notebook mit passendem Besitzer kopieren
# COPY --chown=trainer notebooks/electricity-prediction_notebook.ipynb .

# legt das Start-Command des Images für die Ausführung des Containers
CMD ["jupyter", "lab", "--ip=0.0.0.0", "--port=8888", "--no-browser"] 