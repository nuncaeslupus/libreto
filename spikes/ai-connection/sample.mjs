// Shared test material: an invented Spanish passage (placeholder cast only).
export const PASSAGE = `Llovía sobre el Blue Lamp cuando Vega entró sacudiéndose el abrigo.
Kit secaba vasos detrás de la barra y no levantó la vista.
—¿Has visto a Alberta? —preguntó Vega.
—Se fue con el paraguas rojo. Dijo que volvería antes del cierre.
Vega pidió un café y se sentó junto a la ventana, mirando la calle Verdi.`;

// The "writing-only assistant" instructions: short on purpose (tokens).
export const SYSTEM = `You are the Prompter, a writing assistant inside a book editor.
You never write the author's prose. You answer briefly, in the language of the question.
You have no tools. Use only the context given.`;

export const QUESTION = `Contexto (escena actual):\n${PASSAGE}\n\nPregunta: ¿Quién es Alberta y qué sabemos de ella en esta escena? Responde en dos frases.`;

export const TYPING = `Clasifica cada nombre propio del texto como person, place u object. Responde SOLO con JSON {"nombre": "tipo"}.\n\nTexto:\n${PASSAGE}`;
