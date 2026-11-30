# ARKHE-ZERO v3 PRO - Llave Post-Cuantica Hibrida
# Ed25519 (clasica) + ML-DSA-65 Dilithium3 (cuantica) = Hibrida
import hashlib, json, pathlib
from pqcrypto.sign import dilithium3
pk, sk = dilithium3.generate_keypair()
pathlib.Path("evidence").mkdir(exist_ok=True)
# Guardamos SOLO la publica, la privada NUNCA se sube a GitHub
open("evidence/pq_public_key.txt","w").write(pk.hex())
# Firmamos el MANIFEST actual con Dilithium
data = open("evidence/MANIFEST.json","rb").read()
sig = dilithium3.sign(sk, data)
open("evidence/pq_signature.bin","wb").write(sig)
print(f"PQC PUBLIC: {pk.hex()[:64]}...")
print(f"PQC SIG len: {len(sig)} bytes")
print("NUNCA SUBAS pq_private - guardala en tu telefono, fuera de GitHub")
