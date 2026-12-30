# Pipeline CI/CD con GitHub Actions

José Ramón Sahuquillo

## 1. Enlaces

- Repositorio: https://github.com/jrsahuquillo/laboratorio-github-actions
- Web publicada: https://jrsahuquillo.github.io/laboratorio-github-actions/

La aplicación es un script de Python que crea una página web. La página dice cuántos minutos al mes puede estar caído un servicio según su disponibilidad.

## 2. Flujo

1. Hago `push` a la rama `main`.
2. GitHub Actions empieza el pipeline solo.
3. Se ejecutan las etapas en orden: build, test y deploy.
4. La página queda publicada en GitHub Pages.

Cada etapa espera a que termine bien la anterior. Si fallan los tests, la página nueva no se publica.

## 3. Etapas

- **Build:** ejecuta `app.py`, que crea la página, y la guarda para usarla después.
- **Test:** ejecuta dos tests. Uno comprueba que el cálculo es correcto y el otro que la página tiene su título.
- **Deploy:** publica en GitHub Pages la página que se guardó en el build. He usado GitHub Pages porque es gratis y no hace falta configurar claves.

## 4. Requisitos del pipeline

- **Automatización completa:** solo tengo que hacer `push`, el resto se hace solo.
- **Separación de etapas:** build, test y deploy están en tres jobs distintos.
- **Pasos reutilizables:** uso acciones ya hechas de GitHub, como `actions/checkout` para descargar el código.
- **Claridad en los logs:** cada paso tiene un nombre que explica lo que hace.
- **Ejecución reproducible:** uso siempre la misma versión de Python (3.13) y de Ubuntu (24.04).
