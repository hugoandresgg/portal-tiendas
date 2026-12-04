# Prueba técnica: portal de tiendas

Vacante: Analista de Desarrollo e IA, La Poción.

Gracias por llegar hasta aquí. Esta prueba se parece mucho al trabajo real del área: te damos un problema pequeño, tú decides cómo resolverlo y nos entregas algo que funcione.

## El contexto

La Poción tiene una intranet propia donde viven los procesos de la compañía: solicitudes entre áreas, compras, tableros, capacitación. Está hecha en Django con PostgreSQL y crece por módulos. Casi todo el desarrollo del área se hace con IA; nuestro trabajo es dirigirla y revisar lo que entrega.

Queremos un módulo nuevo: un portal público de tiendas, para que una clienta encuentre dónde comprar La Poción cerca de ella y sepa cómo llegar.

## Lo que tienes que entregar

Un MVP que corra en `localhost`. Si prefieres desplegarlo, puedes usar la capa gratuita de Vercel, pero no es obligatorio ni suma puntos.

El portal debe:

1. Leer las tiendas del archivo `datos/tiendas.xlsx` de este repositorio.
2. Mostrar las tiendas en una página que se pueda usar bien desde el celular.
3. Dejar que la persona encuentre las tiendas de su ciudad.
4. Tener en cada tienda una acción de "Cómo llegar" que abra la navegación hasta allá.

## Las reglas

- **Solo su ciudad.** La visitante ve las tiendas de su ciudad, nunca el listado completo de todas las ciudades. Cómo lo resuelves en `localhost` es decisión tuya; cuéntanos por qué.
- **La marca.** Usa la paleta de `marca/colores.md` y respeta el papel de cada color. Fondo blanco.
- **Que no parezca una plantilla.** Queremos ver criterio de diseño propio, no la página genérica que entrega una IA sin dirección.
- **Los datos vienen como vienen.** Las tiendas del Excel son ficticias, pero el archivo trae las imperfecciones de una exportación de verdad. Decide qué hacer con ellas y déjalo escrito.
- **Sin servicios de pago.** Nada que exija tarjeta de crédito.
- **Seguridad.** Trátalo como algo que va a quedar público en internet.
- **Stack libre.** Usa lo que quieras, pero explícanos cómo se integraría después a una intranet en Django.
- **Usa IA.** Toda la que quieras y la herramienta que prefieras. Lo que evaluamos es cómo la diriges y cómo revisas lo que te entrega.

## Cómo se entrega

Un repositorio en GitHub, tuyo, con:

- El código y un `README.md` con los pasos para correrlo desde cero.
- Un archivo `DECISIONES.md`, de una página máximo, que responda:
  - Qué decidiste y por qué.
  - Qué dejaste por fuera y por qué.
  - Qué hiciste con los datos que venían mal.
  - Qué cambiaría si mañana fueran 2.000 tiendas en cuatro países.
- Las instrucciones que le diste a la IA: tu archivo de reglas (`CLAUDE.md`, `AGENTS.md` o el que uses) y los prompts principales.
- El historial de commits tal como quedó. No lo aplastes en un solo commit.

Envía el enlace del repositorio a wcastro@lapocion.com.

## Tiempos

- **Dedicación esperada:** unas 4 horas. No buscamos que esté completo, buscamos ver cómo priorizas.
- **Entrega:** sábado 5 de diciembre, 12:00 del mediodía. Lo que se suba después no cuenta.
- **Presentación:** lunes 7 de diciembre. Tendrás 10 minutos para mostrarlo funcionando y contarnos tus decisiones.

## Qué miramos

| Criterio | Peso |
|---|---|
| Funciona y se puede correr siguiendo tu README | 25 % |
| Criterio: decisiones, prioridades y manejo de los datos | 25 % |
| Diseño y uso de la marca | 20 % |
| Seguridad | 15 % |
| Cómo dirigiste y revisaste a la IA | 15 % |

Si algo del enunciado no está claro, toma la decisión que te parezca más sensata y escríbela en `DECISIONES.md`. Eso también es parte de la prueba.
