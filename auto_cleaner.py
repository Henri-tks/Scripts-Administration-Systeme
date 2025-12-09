import os
import time
import shutil

TARGET_DIR = "./temp_logs"
DAYS_KEEP = 7  # Supprimer fichiers vieux de +7 jours

def clean_old_files(folder):
    now = time.time()
    cutoff = now - (DAYS_KEEP * 86400)
    
    if not os.path.exists(folder):
        print(f"Dossier {folder} introuvable.")
        return

    for filename in os.listdir(folder):
        file_path = os.path.join(folder, filename)
        if os.path.isfile(file_path):
            file_mtime = os.path.getmtime(file_path)
            if file_mtime < cutoff:
                os.remove(file_path)
                print(f"[SUPPRIMÉ] {filename}")

if __name__ == "__main__":
    clean_old_files(TARGET_DIR)