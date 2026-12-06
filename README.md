# Sesiones seguras en Django

Proyecto con inicio de sesión, página protegida y cierre de sesión usando el sistema de sesiones de Django.

## Cómo ejecutarlo

```bash
python -m venv venv
venv\Scripts\activate          # Windows
pip install -r requirements.txt
python manage.py migrate
python manage.py crear_usuarios
python manage.py runserver_plus --cert-file cert.crt
```

Abre **https://localhost:8000/login/** (el navegador avisará del certificado autofirmado; acepta continuar).

Cuentas de prueba (usa un perfil de navegador distinto para cada una):

| Usuario    | Contraseña      |
|------------|-----------------|
| usuario1   | Clave-Prueba-1  |
| usuario2   | Clave-Prueba-2  |

### Almacenamiento
Se usa `django.contrib.sessions.backends.db`.
- **Permanece en Django (servidor):** la tabla `django_session` guarda el ID, los datos de la sesión (por ejemplo el id del usuario autenticado) y la fecha de expiración.
- **Recibe el navegador:** solo la cookie `sessionid`, que contiene un identificador aleatorio. No contiene datos del usuario.

### Atributos de la cookie
| Ajuste | Valor | Para qué sirve |
|--------|-------|----------------|
| `SESSION_COOKIE_SECURE` | `True` | El navegador solo envía la cookie por HTTPS. |
| `SESSION_COOKIE_HTTPONLY` | `True` | JavaScript no puede leer la cookie (reduce el robo por XSS). |
| `SESSION_COOKIE_SAMESITE` | `Lax` | La cookie no se envía en peticiones POST iniciadas desde otros sitios (protege contra CSRF), pero sí cuando el usuario llega con un enlace normal. |

**Por qué `Lax`:** la aplicación es de un solo sitio y no recibe formularios de terceros. `Strict` también funcionaría, pero haría que al entrar desde un enlace externo el usuario aparezca sin sesión la primera vez. `Lax` da protección contra CSRF sin ese inconveniente.


### Expiración
- Plazo: **`SESSION_COOKIE_AGE = 90` segundos**.
- Se cuenta **desde el inicio de sesión**, porque `SESSION_SAVE_EVERY_REQUEST = False` (la sesión no se renueva con cada petición).

### Regeneración del identificador
- Al abrir `/login/` se crea una sesión anónima (el fragmento de su ID se muestra en la página).
- Al iniciar sesión, Django ejecuta `login()`, que genera un ID nuevo (`cycle_key`). Así se evita la fijación de sesión.
- Al cerrar sesión, `logout()` elimina la sesión; al abrir `/login/` de nuevo se crea otra anónima y al entrar cambia otra vez.

## Pruebas y evidencias

Guarda las capturas con el nombre del caso. Oculta contraseñas y valores completos de cookies; en regeneración deja visibles solo los primeros caracteres.

| Prueba | Qué hacer | Resultado esperado | Captura |
|--------|-----------|--------------------|---------|
| Acceso sin sesión | Abrir `/perfil/` sin iniciar sesión | Redirige a `/login/` | `acceso_sin_sesion.png` |
| Credenciales incorrectas | Login con contraseña mala y luego abrir `/perfil/` | Mensaje de error; `/perfil/` sigue restringida | `credenciales_incorrectas.png` |
| Cookie de sesión | Login por HTTPS y revisar F12 > Application > Cookies | Secure, HttpOnly y SameSite=Lax | `cookie_sesion.png` |
| Regeneración | Comparar fragmento de ID en `/login/` y en `/perfil/`; repetir tras cerrar sesión | El ID cambia | `regeneracion_1.png`, `regeneracion_2.png` |
| Sesiones simultáneas | usuario1 en un perfil, usuario2 en otro, abrir `/perfil/` en ambos | Cada uno ve su usuario | `sesiones_simultaneas.png` |
| Cierre de sesión | Cerrar sesión en un perfil y pedir `/perfil/` en ambos | El que cerró pide login; el otro conserva acceso | `cierre_sesion.png` |
| Expiración | Login, entrar a `/perfil/`, esperar más de 90 s y recargar | Pide autenticación | `expiracion.png` |

