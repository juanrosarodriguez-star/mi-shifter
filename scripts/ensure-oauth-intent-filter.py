#!/usr/bin/env python3
"""Garantiza que AndroidManifest.xml tenga el intent-filter de la
redirección OAuth (com.juanma.mishifter:/oauth2redirect).

`npx cap sync` puede tocar el manifiesto, así que este script se ejecuta
después de cada sync (también en el workflow de GitHub Actions) y es
idempotente: si el filtro ya existe, no cambia nada.
"""
import pathlib
import sys

MANIFEST = pathlib.Path(__file__).resolve().parent.parent / "android" / "app" / "src" / "main" / "AndroidManifest.xml"

FILTER = """            <!-- Devolución del login de Google (navegador del sistema -> app).
                 Debe coincidir con REDIRECT_URI en index.html:
                 com.juanma.mishifter:/oauth2redirect -->
            <intent-filter>
                <action android:name="android.intent.action.VIEW" />
                <category android:name="android.intent.category.DEFAULT" />
                <category android:name="android.intent.category.BROWSABLE" />
                <data android:scheme="com.juanma.mishifter" android:host="oauth2redirect" />
            </intent-filter>
"""

def main() -> int:
    text = MANIFEST.read_text(encoding="utf-8")
    if 'android:scheme="com.juanma.mishifter"' in text:
        print("intent-filter OAuth ya presente en AndroidManifest.xml")
        return 0
    anchor = """                <category android:name="android.intent.category.LAUNCHER" />
            </intent-filter>
"""
    if anchor not in text:
        print("ERROR: no se encontró el intent-filter LAUNCHER en AndroidManifest.xml", file=sys.stderr)
        return 1
    text = text.replace(anchor, anchor + "\n" + FILTER, 1)
    MANIFEST.write_text(text, encoding="utf-8")
    print("intent-filter OAuth añadido a AndroidManifest.xml")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
