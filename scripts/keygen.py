# ARKHE-ZERO - PolyForm Noncommercial 1.0.0 - 51% Humano / 49% IA - [PROPUESTA] Gobernanza, no coautoria legal
import subprocess, pathlib, hashlib
pathlib.Path("keys").mkdir(exist_ok=True)
print("Generando Ed25519...")
subprocess.run(["openssl","genpkey","-algorithm","ED25519","-out","keys/ed25519-private.pem"], check=False)
subprocess.run(["openssl","pkey","-in","keys/ed25519-private.pem","-pubout","-out","keys/ed25519-public.pem"], check=False)
print("Publica solo keys/ed25519-public.pem. NUNCA subas keys/ed25519-private.pem")
print("ML-KEM-768: si openssl no lo tiene, usa liboqs. Marcado como [SIN VERIFICAR] hasta que lo pruebes en Termux")
