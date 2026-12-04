# Start Container
## Problem mit `./notebooks`
- auf dem Host allen Lese und Schreibrechte geben `chmod 0333 <notebook>`
  - Nachteil, alle dürfen auf dem Host die Notebooks ändern
- die Notebooks auf den Container kopieren und dadrin lassen
- im Container mit root-Benutzer arbeiten 

## Ohne Benutzer
`docker run --rm -p 8888:8888 --mount "type=bind,src=./notebooks,target=/work" team-dev:0.1`
Damit kann Juypter im Container nur lesend auf das Notebook zugreifen, da die Datei mit dem root (uid=0) eingehängt wird.

## Mit Benutzerrechten auf Einhängen
`docker run --rm -p 8888:8888 --user "$(id -u):$(id -g)" --mount "type=bind,src=./notebooks,target=/work" team-dev:0.1`
Jupyter kann nicht auf die Notebooks zugreifen, da der innere Benutzer "trainer/kurs" keine Berechtigung hat um auf die notebooks des Benutzers "id -u" zu zu greifen.

Möglicher Fix: 
- Benutzer im Container wieder auf root (uid=0) setzen

