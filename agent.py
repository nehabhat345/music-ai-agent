from smolagents import (
    CodeAgent,
    DuckDuckGoSearchTool,
    LiteLLMModel,
    tool
)


# --------------------------
# User Preference Tool
# --------------------------

@tool
def get_user_music_preferences(name: str) -> str:
    """
    Gets user's music preferences.

    Args:
        name: user name
    """

    users = {

        "Neha": """
Likes:
- K-drama songs
- FIFA songs
- Cocktail 2 songs
- Mashooqa style songs
- Energetic and catchy songs

Does not like:
- Arijit Singh songs
""",

        "John": """
Likes:
- Rock music
- EDM
- Party songs
"""
    }


    return users.get(
        name,
        "No preference found. Suggest general music."
    )



# --------------------------
# Music Style Tool
# --------------------------

@tool
def music_style(event: str) -> str:
    """
    Suggest music style based on event.

    Args:
        event: birthday, wedding, workout
    """

    if event.lower() == "birthday":

        return """
Music style:
- K-drama vibe
- International pop
- Bollywood party
- Dance songs
"""


    elif event.lower() == "wedding":

        return """
Music style:
- Romantic songs
- Wedding classics
"""


    elif event.lower() == "workout":

        return """
Music style:
- EDM
- High energy songs
"""


    return "General playlist"



# --------------------------
# Model
# --------------------------

model = LiteLLMModel(
    model_id="ollama/llama3.1"
)



# --------------------------
# Agent
# --------------------------

agent = CodeAgent(

    tools=[
        DuckDuckGoSearchTool(),
        get_user_music_preferences,
        music_style
    ],

    model=model,

    max_steps=5,

    verbosity_level=2
)



# --------------------------
# Run Agent
# --------------------------

result = agent.run(
"""
Create a birthday playlist for Neha.

Steps:
1. First get Neha's music preference.
2. Understand her preferred music style.
3. Search the internet for latest songs matching her taste.
4. Create a final playlist.
"""
)


print(result)

agent.push_to_hub(
    "music-recommendation-agent"
)