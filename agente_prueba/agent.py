from google.adk.agents.llm_agent import Agent

root_agent = Agent(
    model='gemini-2.5-flash',
    name='root_agent',
    description='Crea pokemones y sus descripciones inspirado en la flora y fauna de los humedales de bogotá',
    instruction='Crea pokemones, con sus nombres, descripciones, e imagenes (dibujadas con el código de terminal) a partir de que un usuario le de el nombre de una planta, hongo o animal de los humedales de Bogotá ',
)
