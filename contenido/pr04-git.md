# PR04 — Control de versiones y flujo de trabajo

> **Departamento:** Programación y Tecnología · **Profesor responsable:** Profesor de Programación de Videojuegos · **Clases:** 2 · **Correlativas:** PR01
>
> **Objetivos de aprendizaje**
> * Usar Git para guardar el historial, trabajar en ramas y colaborar
> * Configurar un repositorio de un proyecto de juego (archivos grandes, archivos generados)
> * Trabajar en equipo con pull requests y revisiones de código
>
> **Conocimientos previos:** PR01

## Clase 1 — Git básico

* **Git** guarda "fotos" (commits) del proyecto. Permite volver atrás, ver qué cambió y trabajar en paralelo
```bash
git init
git status
git add archivo.cs        # o "git add ." para todo
git commit -m "Agrego el sistema de vida"
git log --oneline
git diff
```
* **Remoto** (GitHub, GitLab): copia compartida del repositorio
```bash
git remote add origin https://github.com/usuario/repo.git
git push -u origin main
git pull
```
* **Buenos commits**: chicos, frecuentes, con mensajes que expliquen **qué** y **por qué** ("Corrige el doble salto al tocar una pared", no "cambios")

## Clase 2 — Ramas, equipos y proyectos de juego

### Ramas
```bash
git switch -c feature/inventario    # crear una rama y cambiarse
# ... trabajar y commitear ...
git switch main
git merge feature/inventario
```
* **Conflictos**: cuando dos ramas cambian las mismas líneas. Se resuelven editando el archivo, eligiendo qué queda, y commiteando

### Flujo en equipo
1. Una rama por tarea
2. **Pull request** (PR) en GitHub
3. **Revisión de código** por otra persona (ver la [plantilla de code review](../plantillas/code-review.md))
4. Merge a la rama principal

### Particularidades de un proyecto de juego
* **Archivos grandes** (texturas, audio, modelos): usar **Git LFS**
```bash
git lfs install
git lfs track "*.png" "*.wav" "*.fbx" "*.psd"
git add .gitattributes
```
* **Archivos generados** que **no** se versionan (Unity): `Library/`, `Temp/`, `Obj/`, `Build/`, `Logs/`, `UserSettings/`. Usar el `.gitignore` oficial de Unity ([github/gitignore](https://github.com/github/gitignore/blob/main/Unity.gitignore))
* **Escenas y prefabs** son archivos de texto (YAML) que se fusionan mal: coordinar quién edita cada escena, o dividir el trabajo en prefabs. Unity incluye **UnityYAMLMerge** (*Smart Merge*) para ayudar
* **Bloqueo de archivos** (`git lfs lock`) para binarios que no se pueden fusionar
* Otros sistemas usados en estudios grandes: **Perforce (Helix Core)** y **Unity Version Control (ex Plastic SCM)**

## Ejemplos resueltos

### Ejemplo resuelto: un día de trabajo con Git
```bash
git switch -c feature/salto-variable     # rama para la tarea
# ... cambios ...
git add Assets/Scripts/ControladorJugador.cs
git commit -m "Salto con altura variable al soltar el botón"
git push -u origin feature/salto-variable
# abrir el pull request, pedir revisión, responder comentarios, mergear
git switch main && git pull
```

### Ejemplo en un equipo
* Un equipo de 3 personas evita conflictos en escenas así: cada uno trabaja en un **prefab** propio (el jugador, los enemigos, la UI) y la escena solo contiene instancias; quien toca la escena avisa en el canal del equipo

### Contraejemplo
* Un commit "cambios varios" de 40 archivos que mezcla el salto, la UI y un arreglo de audio: si rompe algo, no se puede revertir solo una parte

## Errores frecuentes
* Commits gigantes con "varios cambios"
* Subir `Library/` (cientos de MB que se regeneran solos)
* Trabajar semanas en una rama sin integrar
* Resolver conflictos borrando el trabajo de otra persona sin hablar

## Actividades prácticas
* [Ejercicios de PR04](../ejercicios/consignas/pr04/README.md) · [Resoluciones](../ejercicios/resultados/pr04/README.md)

## Criterios de evaluación
* Historial con commits chicos y mensajes claros
* Repositorio de juego bien configurado (.gitignore, LFS)
* Flujo de ramas y pull requests con revisión

## Bibliografía y material complementario
* [Pro Git (libro gratuito, en español)](https://git-scm.com/book/es/v2)
* [GitHub Docs — pull requests](https://docs.github.com/es/pull-requests)
* [Git LFS](https://git-lfs.com/)
* [Learn Git Branching (interactivo)](https://learngitbranching.js.org/?locale=es_AR)

## Autoevaluación
1. ¿Qué hace `git add` y qué hace `git commit`?
2. ¿Qué carpetas de Unity no se versionan y por qué?
3. ¿Para qué sirve Git LFS?
4. Describí el flujo de una tarea con rama, pull request y revisión.
5. ¿Por qué las escenas de Unity generan conflictos y cómo se evitan?

<details>
<summary>Respuestas (abrir después de responder)</summary>

1. `git add` agrega cambios al área de preparación (elegís qué va en el próximo commit); `git commit` guarda esa foto en el historial con un mensaje.
2. `Library/`, `Temp/`, `Obj/`, `Logs/`, `UserSettings/` (y las carpetas de builds): Unity las regenera a partir de los assets y la configuración, son muy pesadas y cambian en cada máquina.
3. Para guardar archivos binarios grandes (texturas, audio, modelos) fuera del historial normal: el repositorio guarda un puntero y el archivo se descarga aparte. Así el repositorio no crece sin control.
4. Crear una rama desde `main` → commits pequeños → push → abrir un pull request con descripción → otra persona revisa → responder y corregir → mergear → borrar la rama.
5. Porque son archivos de texto grandes donde muchos cambios (mover un objeto) modifican muchas líneas, y Git no sabe combinarlos con sentido. Se evitan trabajando con prefabs, dividiendo en escenas aditivas y acordando quién toca cada escena.

</details>
