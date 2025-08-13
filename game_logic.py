"""
Game logic and AI functions
"""
import random

def calculate_damage(attack_power, pokemon_strength):
    """Calculate damage based on attack power and Pokémon strength"""
    base_damage = attack_power + (pokemon_strength // 10)
    # Add some randomness (85-115% of base damage)
    multiplier = random.uniform(0.85, 1.15)
    final_damage = int(base_damage * multiplier)
    return max(1, final_damage)  # Minimum 1 damage

def get_ai_action(ai_pokemon, player_hp, ai_hp):
    """Determine AI's next action based on current battle state"""
    
    # AI strategy:
    # - If AI health is low (< 25%), prefer defensive actions
    # - If player health is low (< 30%), go for strong attacks
    # - Otherwise, use a balanced approach
    
    ai_hp_percentage = ai_hp / ai_pokemon['hp']
    player_hp_low = player_hp < 30
    
    # 20% chance to defend if AI health is low
    if ai_hp_percentage < 0.25 and random.random() < 0.3:
        return {"type": "defend"}
    
    # Choose attack based on strategy
    attacks = ai_pokemon['attacks']
    
    if player_hp_low:
        # Prefer stronger attacks when player is weak
        weights = [1, 2, 3]  # Favor stronger attacks
    else:
        # Balanced approach
        weights = [3, 2, 1]  # Slightly favor weaker attacks for longer battles
    
    chosen_attack = random.choices(attacks, weights=weights)[0]
    
    return {
        "type": "attack",
        "attack": chosen_attack
    }

def apply_map_effects(damage, attack_type, map_data):
    """Apply map-specific effects to damage"""
    if not map_data:
        return damage
    
    map_name = map_data.get('name', '')
    
    # Volcanic Arena boosts Fire attacks
    if map_name == "Volcanic Arena" and 'fire' in attack_type.lower():
        damage = int(damage * 1.1)
    
    # Thunder Plains boosts Electric attacks  
    elif map_name == "Thunder Plains" and 'electric' in attack_type.lower():
        damage = int(damage * 1.1)
    
    return damage
