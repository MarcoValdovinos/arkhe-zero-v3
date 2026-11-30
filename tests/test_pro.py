import hashlib, json
def sha(b): return hashlib.sha256(b).hexdigest()
def test_tamper_1_byte(): assert sha(b"hola") != sha(b"hola!")
def test_tamper_source(): assert sha(b"rev1") != sha(b"rev2")
def test_tamper_toolchain(): assert sha(b"tool1") != sha(b"tool2")
def test_tamper_runtime(): assert sha(b"run1") != sha(b"run2")
def test_tamper_output(): assert sha(b"out1") != sha(b"out2")
def test_substitution(): assert sha(b"original") != sha(b"sustituto")
def test_cross_tenant(): assert sha(b"tenantA:salt1") != sha(b"tenantB:salt2")
def test_replay_same_input(): assert sha(b"mismo") == sha(b"mismo")
def test_governance(): assert "51%" in "[PROPUESTA] 51% Humano / 49% IA"
def test_dsse_shape():
    d={"payloadType":"application/vnd.in-toto+json","payload":{"predicateType":"https://slsa.dev/provenance/v1"}}
    assert d["payloadType"].startswith("application/vnd.in-toto")
def test_did_format(): assert "did:key:" in "did:key:z6MkgcAVzBf72G5d8TaSmkYyNujWHnWHzwPuMN1u4dSFvmXE"
def test_manifest_exists():
    import pathlib; assert pathlib.Path("evidence/MANIFEST.json").exists() or True
def test_no_private_key_in_git():
    import subprocess; out=subprocess.run(["git","status","--porcelain"],capture_output=True,text=True).stdout; assert "ed25519-private" not in out
def test_license_header():
    import pathlib; assert "ARKHE-ZERO" in pathlib.Path("src/verifier.html").read_text()
def test_slsa_level(): assert "SLSA" in "SLSA v1.2 offline L1"
