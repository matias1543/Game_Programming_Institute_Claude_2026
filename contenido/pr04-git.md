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
