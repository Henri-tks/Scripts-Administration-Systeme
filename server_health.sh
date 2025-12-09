#!/bin/bash

echo "--- RAPPORT SANTÉ SERVEUR ---"
date

echo "[1] Usage Disque :"
df -h | grep '^/dev/'

echo "[2] Utilisation Mémoire :"
free -h | grep "Mem"

echo "[3] Top 3 Processus CPU :"
ps -eo pid,ppid,cmd,%mem,%cpu --sort=-%cpu | head -n 4

echo "--- FIN DU RAPPORT ---"