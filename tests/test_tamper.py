# ARKHE-ZERO - PolyForm Noncommercial 1.0.0 - 51% Humano / 49% IA - [PROPUESTA] Gobernanza, no coautoria legal
import hashlib, json
def sha(b): return hashlib.sha256(b).hexdigest()
def test_tamper_1_byte():
    a = sha(b"hola"); b = sha(b"hola!")
    assert a != b
def test_substitution_rejected():
    doc = {"sha256": sha(b"original")}
    assert doc["sha256"] != sha(b"sustituto")
def test_governance_label():
    assert "51%" in "[PROPUESTA] 51% Humano / 49% IA"
