#!/bin/bash
# launch.sh — puerta con ESPERA + lanzamiento directo de Codex para
# resortes-pendulo v1.0.0. Puesto 19 de la cola Magi (detrás de
# rosa-venus): espera a que el vídeo anterior exista, a que la
# carga baje de 4 y a que no haya ningún `codex exec` corriendo;
# solo entonces lanza.
# Espera hasta 6 horas (720 esperas de 30 s); si no se abre, sale
# sin lanzar y el agente principal lo relanza.
# OJO: este archivo usa el truco de corchetes en el pgrep
# ('codex[ ]exec') para que la propia línea de comandos nunca
# contenga el literal; el comando que lanza este guion tampoco
# debe contenerlo (lección 2026-12-06).
cd /home/rixuko/resortes-pendulo || exit 1
_GATE_OPEN=0
for _i in $(seq 1 720); do
  _LOAD=$(awk '{print $1}' /proc/loadavg)
  _OK=$(awk -v l="$_LOAD" 'BEGIN{print (l < 4)}')
  if [ "$_OK" = "1" ] && ! pgrep -f 'codex[ ]exec' >/dev/null 2>&1 && [ -f /home/rixuko/rosa-venus/video/rosa-venus-9x16-v100.mp4 ]; then
    _GATE_OPEN=1
    break
  fi
  sleep 30
done
if [ "$_GATE_OPEN" != "1" ]; then
  echo "puerta no se abrio en 720 esperas, no se lanza" > codex-resortes-pendulo.log
  exit 2
fi
codex exec --approve-for-me --skip-git-repo-check < SPEC.md > codex-resortes-pendulo.log 2>&1
echo "codex exit=$?" >> codex-resortes-pendulo.log
