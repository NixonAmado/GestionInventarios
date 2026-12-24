# Gestión de Inventarios

Aplicación para controlar el inventario y las ventas de una tienda de vestidos de baño que vende en local, por redes sociales y a través de revendedoras.

> **Estado:** en diseño. Todavía no hay código ejecutable; el repositorio contiene las decisiones y los diagramas que guiarán la implementación.

## Qué problema resuelve
- Saber qué prendas hay realmente disponibles, por talla y color.
- Llevar separados y abonos sin perder la cuenta de lo que debe cada clienta.
- Distinguir el ingreso del negocio de la ganancia de cada vendedora.
- Explicar cualquier descuadre: quién movió una prenda, cuándo y por qué.

## Tecnologías previstas
| Parte | Tecnología |
|---|---|
| Aplicación | Flutter |
| API | .NET con Entity Framework Core |
| Base de datos | PostgreSQL |

## Decisiones de diseño destacadas
- **Kardex inmutable:** el inventario se explica por sus movimientos. Un error se corrige con un movimiento contrario, nunca editando el pasado.
- **Concurrencia optimista:** si dos vendedoras venden la misma prenda a la vez, solo una venta se registra.
- **Sesiones con rotación de refresh token:** reutilizar un token ya usado cierra todas las sesiones del usuario.
- **Permisos validados en la API:** costos y márgenes solo se envían al administrador; la app no los recibe para luego ocultarlos.

## Documentación
| Documento | Contenido |
|---|---|
| [Índice y decisiones](docs/diseno/README.md) | Punto de partida del diseño |
| [Estándares](docs/diseno/00-estandares.md) | Nomenclatura, glosario y visibilidad por rol |
| [Modelo de datos](docs/diseno/01-erd.drawio) | Diagrama entidad-relación |
| [Flujos](docs/diseno/02-flujos.drawio) | Venta, separado, cambios, devoluciones |
| [Estados](docs/diseno/03-estados.drawio) | Ciclo de vida de órdenes y stock |
| [Secuencias](docs/diseno/04-secuencias.drawio) | Venta concurrente e inicio de sesión |
| [Endpoints](docs/diseno/05-endpoints.md) | Mapa de la API por rol |

Los archivos `.drawio` se abren en [draw.io](https://app.diagrams.net) o con su extensión para VS Code.

## Forma de trabajo
- Una rama por tema, integrada a `main` mediante pull request.
- [Convención de commits](.github/commit-message-instructions.md): Conventional Commits con gitmoji.
