"""Restore pinned native libraries from the upstream release APK (Gradle re-verifies each hash)."""
import io,json,hashlib,pathlib,urllib.request,zipfile
url="https://github.com/hamvex/AetherGUI/releases/download/v2.2.0/Aethon-VPN-v2.2.0-Android-Universal.apk"
z=zipfile.ZipFile(io.BytesIO(urllib.request.urlopen(url).read()))
libs={hashlib.sha256(z.read(n)).hexdigest():n for n in z.namelist() if n.endswith(".so")}
base=pathlib.Path(__file__).resolve().parent.parent/"native-inputs/android"
for manifest,folder in (("verified-native-inputs.json","verified-jni"),("verified-helper-inputs.json","verified-helpers")):
    for path,meta in json.loads((base/manifest).read_text()).items():
        out=base/folder/path
        out.parent.mkdir(parents=True,exist_ok=True)
        out.write_bytes(z.read(libs[meta["sha256"]]))
print("Native libraries restored")
# The pinned manifest hashes were taken with Windows (CRLF) line endings.
for m in base.glob("*.json"):
    m.write_bytes(m.read_bytes().replace(b"\r\n", b"\n").replace(b"\n", b"\r\n"))
