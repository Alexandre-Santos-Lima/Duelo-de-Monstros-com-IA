"""
Pokémon data and game configuration
"""

def get_all_pokemon():
    """Return all available Pokémon"""
    return {
        "1": {
            "id": "1",
            "name": "Flamewyrm",
            "type": "Fire",
            "hp": 100,
            "strength": 85,
            "description": "A fierce dragon-like Pokémon with blazing attacks.",
            "sprite": "🔥",
            "attacks": [
                {"name": "Flame Burst", "power": 25, "description": "A burst of intense flames"},
                {"name": "Dragon Claw", "power": 30, "description": "Sharp claws infused with draconic power"},
                {"name": "Inferno", "power": 40, "description": "A devastating fire attack that burns everything"}
            ]
        },
        "2": {
            "id": "2",
            "name": "Aquastorm",
            "type": "Water",
            "hp": 120,
            "strength": 75,
            "description": "A powerful water Pokémon that commands the seas.",
            "sprite": "🌊",
            "attacks": [
                {"name": "Water Pulse", "power": 20, "description": "A pulsing wave of water"},
                {"name": "Hydro Cannon", "power": 35, "description": "A high-pressure water blast"},
                {"name": "Tsunami", "power": 45, "description": "A massive tidal wave that crashes down"}
            ]
        },
        "3": {
            "id": "3",
            "name": "Voltshock",
            "type": "Electric",
            "hp": 80,
            "strength": 95,
            "description": "A lightning-fast Electric type with shocking power.",
            "sprite": "⚡",
            "attacks": [
                {"name": "Thunder Bolt", "power": 30, "description": "A quick bolt of lightning"},
                {"name": "Electric Storm", "power": 35, "description": "Multiple lightning strikes"},
                {"name": "Mega Volt", "power": 50, "description": "An overwhelming electrical discharge"}
            ]
        },
        "4": {
            "id": "4",
            "name": "Terraforce",
            "type": "Ground",
            "hp": 140,
            "strength": 70,
            "description": "A sturdy Ground type with incredible defensive capabilities.",
            "sprite": "🗻",
            "attacks": [
                {"name": "Rock Throw", "power": 20, "description": "Hurls large rocks at the opponent"},
                {"name": "Earthquake", "power": 30, "description": "Causes the ground to shake violently"},
                {"name": "Mountain Crush", "power": 35, "description": "Summons a massive boulder to crush enemies"}
            ]
        },
        "5": {
            "id": "5",
            "name": "Shadowmist",
            "type": "Dark",
            "hp": 90,
            "strength": 90,
            "description": "A mysterious Dark type that strikes from the shadows.",
            "sprite": "🌙",
            "attacks": [
                {"name": "Shadow Ball", "power": 25, "description": "A sphere of dark energy"},
                {"name": "Dark Pulse", "power": 32, "description": "Releases a pulse of malevolent energy"},
                {"name": "Nightmare", "power": 38, "description": "Inflicts terrifying visions on the opponent"}
            ]
        }
    }

def get_pokemon_by_id(pokemon_id):
    """Get a specific Pokémon by ID"""
    pokemon_dict = get_all_pokemon()
    return pokemon_dict.get(pokemon_id)

def get_all_maps():
    """Return all available battle maps"""
    return {
        "1": {
            "id": "1",
            "name": "Volcanic Arena",
            "description": "A fiery battleground surrounded by active volcanoes",
            "background": "🌋",
            "effect": "Fire attacks deal 10% more damage"
        },
        "2": {
            "id": "2",
            "name": "Crystal Caverns",
            "description": "A mysterious underground cave filled with glowing crystals",
            "background": "💎",
            "effect": "All attacks have a chance to critical hit"
        },
        "3": {
            "id": "3",
            "name": "Thunder Plains",
            "description": "An open field crackling with electrical energy",
            "background": "⚡",
            "effect": "Electric attacks deal 10% more damage"
        },
        "4": {
            "id": "4",
            "name": "Mystic Forest",
            "description": "An ancient forest filled with magical energy",
            "background": "🌲",
            "effect": "HP regeneration increased by 5 each turn"
        }
    }
