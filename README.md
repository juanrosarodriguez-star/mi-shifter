# Mi Shifter Calendar

Calendario mensual estilo **Shifter**, sincronizado con **Google Calendar**, como aplicación Android instalable (APK).

Lo que se ve en cada casilla del mes, sin tener que tocarla: el texto del turno o apunte, con su color de fondo, su color de letra, negrita y tipo de letra. Los estilos se guardan dentro de la descripción del evento en Google Calendar como `[SHIFTER:{...}]`, así se ven igual en todos los dispositivos.

## Descargar la APK

Cada vez que se sube un cambio a `main`, GitHub construye la APK automáticamente:

1. Abre **Actions** en este repositorio → ejecución más reciente de **Build APK**.
2. Al final de la ejecución, en **Artifacts**, descarga **mi-shifter-apk-debug**.
3. Descomprime el ZIP, copia el `app-debug.apk` al móvil e instálalo (permite "instalar desde esta fuente" si el móvil lo pide).

> Es una APK **debug** (sin firmar para Play Store). Sirve para instalarla directamente en tu móvil. No es necesario subirla a Google Play.

## Primer uso: conectar Google Calendar

La app no trae ninguna cuenta ni clave guardada: cada usuario pone su propio ID de cliente OAuth.

1. En [Google Cloud Console](https://console.cloud.google.com/) crea un proyecto (o usa uno existente).
2. **APIs y servicios → Pantalla de consentimiento OAuth**: configúrala como usuario externo, añade tu correo como usuario de prueba y añade el permiso (scope) `https://www.googleapis.com/auth/calendar.events`.
3. **APIs y servicios → Credenciales → Crear credenciales → ID de cliente OAuth → Aplicación web**.
   - Añade en **URI de redirección autorizados** exactamente:
     - `com.juanma.mishifter:/oauth2redirect`
   - (Esa redirección es la que usa la APK para volver a la app tras iniciar sesión en el navegador.)
4. Copia el **ID de cliente** (termina en `.apps.googleusercontent.com`).
5. En la app, pulsa **⚙️**, pega el ID de cliente, elige el tipo de letra si quieres, y pulsa **Guardar y conectar**.
6. Se abre el navegador del sistema (Chrome) para iniciar sesión con Google. Al aceptar, vuelve solo a la app y sincroniza el mes.
   - En la versión web/PWA el login usa el flujo de Google Identity Services; en la APK se abre el navegador del sistema porque Google bloquea el login dentro de un WebView.

Si la sincronización caduca, basta con pulsar **Sync** de nuevo.

## Presets y estilos

- **Mañana / Tarde / Noche / Libre / Resaltar**: colores y negrita ya preparados.
- Cada apunte permite cambiar fondo, color de letra, negrita, pintar la casilla entera y tipo de letra.
- El tipo de letra de toda la app se cambia en **⚙️ → Tipo de letra**.

## Compilar la APK en local

Requisitos: Node 20, Java 17, Android SDK (API 35) y Gradle 8.11.1.

```bash
npm ci
mkdir -p www && cp index.html manifest.json www/
npx cap sync android
python3 scripts/ensure-oauth-intent-filter.py
cd android && gradle assembleDebug
# APK en: android/app/build/outputs/apk/debug/app-debug.apk
```

> El `gradle-wrapper.jar` no se guarda en el repositorio (es binario); por eso la compilación usa Gradle instalado, no `./gradlew`. Los iconos y el splash son vectores XML, no PNG, por el mismo motivo.

## Estructura del repositorio

| Archivo | Qué es |
|---|---|
| `index.html` | La app completa (calendario, estilos Shifter, sincronización con Google). Es la única fuente de la interfaz. |
| `manifest.json` | Manifiesto PWA (nombre, colores, icono). |
| `package.json` / `capacitor.config.json` | Envoltorio Capacitor: `com.juanma.mishifter`, `Mi Shifter Calendar`. |
| `android/` | Proyecto Android generado por Capacitor (no se edita a mano salvo `AndroidManifest.xml`, que tiene el intent-filter de la redirección OAuth). |
| `.github/workflows/build-apk.yml` | Construye la APK debug en cada push a `main` y la publica como artefacto. |

La carpeta `www/` se genera en la compilación copiando `index.html` y `manifest.json`; no se guarda en el repositorio.

## Notas

- La app solo lee y escribe eventos del calendario principal (`primary`).
- Los tokens de Google se guardan solo en el móvil, en el almacenamiento local de la app. No hay ningún servidor propio.
- Para publicar en Google Play haría falta firmar la APK en modo release con un keystore propio; eso es un paso aparte y no está incluido en esta APK debug.
