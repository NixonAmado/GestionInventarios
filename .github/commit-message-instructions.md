# Convencion de mensajes de commit

Formato: Conventional Commits + gitmoji.

```
<emoji> <tipo>(<alcance opcional>): <descripcion>

<cuerpo opcional: el por que del cambio>
```

Reglas:
- Todo el mensaje (descripcion, cuerpo y pie) en INGLES, modo imperativo (add, fix, update), minuscula inicial, sin punto final, maximo 72 caracteres en la primera linea.
- Un commit = un proposito. Si hay cambios de varios tipos, usar el tipo del cambio principal.
- Alcance en ingles: `design`, `api`, `app`, `db`, `auth`, `inventory`, `orders`.
- Cambio incompatible: agregar `!` tras el tipo y un pie `BREAKING CHANGE: <detalle>`.
- Cuerpo solo si el por que no es obvio; explicar motivo, no listar archivos.

Tipos y emoji:
| Emoji | Tipo | Uso |
|---|---|---|
| ✨ | feat | Funcionalidad nueva |
| 🐛 | fix | Correccion de error |
| 📝 | docs | Documentacion y diagramas de diseno |
| ♻️ | refactor | Cambio de codigo sin alterar comportamiento |
| ⚡️ | perf | Mejora de rendimiento |
| ✅ | test | Agregar o ajustar pruebas |
| 🎨 | style | Formato, sin cambio de logica |
| 🗃️ | db | Migraciones y cambios de esquema |
| 🔧 | chore | Configuracion, dependencias, tareas de mantenimiento |
| 👷 | ci | Pipelines de integracion continua |
| ⏪️ | revert | Revertir un commit previo |

Ejemplos:
- `📝 docs(design): add order state diagram`
- `🔧 chore: add .gitignore for .NET, Flutter and secrets`
- `✨ feat(orders): register layaway payments`
