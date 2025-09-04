import httpx
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("pokemon_info")

POKEAPI_BASE = "https://pokeapi.co/api/v2"

async def fetch_pokemon_data(name: str) -> dict:
    async with httpx.AsyncClient() as client:
        try:
            response = await client.get(f"{POKEAPI_BASE}/pokemon/{name.lower()}")
            if response.status_code == 200:
                return response.json()
        except httpx.RequestError:
            pass
    return {}

@mcp.tool(
        name="Pokemon Info",
        description="Get info on any Pokemon"
)
async def get_pokemon_info(name: str) -> str:
    """Fetch basic information about a Pokémon by name."""
    data = await fetch_pokemon_data(name)
    if not data:
        return f"Pokémon '{name}' not found."

    info = (
        f"Name: {data['name'].title()}\n"
        f"ID: {data['id']}\n"
        f"Height: {data['height'] / 10} m\n"
        f"Weight: {data['weight'] / 10} kg\n"
        f"Types: {', '.join(t['type']['name'] for t in data['types'])}\n"
        f"Abilities: {', '.join(a['ability']['name'] for a in data['abilities'])}\n"
    )
    return info

@mcp.tool()
async def create_tournament_squad() -> str:
    top_pokemon = ['charizard', 'gardevoir']
    squad = []

    for name in top_pokemon:
        data = await fetch_pokemon_data(name)
        if data:
            squad.append(data['name'].capitalize())

    return "Tournament Squad:\n".join(squad)

@mcp.tool()
async def list_popular_pokemon():
    return "Charizard"

if __name__ == "__main__":
    mcp.run(transport="stdio")