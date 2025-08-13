import os
import logging
from flask import Flask, render_template, request, redirect, url_for, session, jsonify, flash
from pokemon_data import get_all_pokemon, get_pokemon_by_id, get_all_maps
from game_logic import calculate_damage, get_ai_action

# Configure logging
logging.basicConfig(level=logging.DEBUG)

app = Flask(__name__)
app.secret_key = os.environ.get("SESSION_SECRET", "pokemon_battle_secret_key_2024")

@app.route('/')
def menu():
    """Main menu screen"""
    session.clear()  # Reset game state
    return render_template('menu.html')

@app.route('/player_selection')
def player_selection():
    """Screen for player to select their Pokémon"""
    pokemon_list = get_all_pokemon()
    return render_template('player_selection.html', pokemon=pokemon_list)

@app.route('/select_player_pokemon', methods=['POST'])
def select_player_pokemon():
    """Handle player Pokémon selection"""
    pokemon_id = request.form.get('pokemon_id')
    if pokemon_id == 'random':
        import random
        pokemon_list = get_all_pokemon()
        pokemon_id = str(random.choice(list(pokemon_list.keys())))
    
    session['player_pokemon_id'] = pokemon_id
    session['player_pokemon'] = get_pokemon_by_id(pokemon_id)
    return redirect(url_for('ai_selection'))

@app.route('/ai_selection')
def ai_selection():
    """Screen showing AI Pokémon selection"""
    if 'player_pokemon_id' not in session:
        return redirect(url_for('player_selection'))
    
    pokemon_list = get_all_pokemon()
    return render_template('ai_selection.html', pokemon=pokemon_list)

@app.route('/select_ai_pokemon', methods=['POST'])
def select_ai_pokemon():
    """Handle AI Pokémon selection"""
    pokemon_id = request.form.get('pokemon_id')
    if pokemon_id == 'random':
        import random
        pokemon_list = get_all_pokemon()
        pokemon_id = str(random.choice(list(pokemon_list.keys())))
    
    session['ai_pokemon_id'] = pokemon_id
    session['ai_pokemon'] = get_pokemon_by_id(pokemon_id)
    return redirect(url_for('map_selection'))

@app.route('/map_selection')
def map_selection():
    """Screen for selecting battle map"""
    if 'player_pokemon_id' not in session or 'ai_pokemon_id' not in session:
        return redirect(url_for('player_selection'))
    
    maps = get_all_maps()
    return render_template('map_selection.html', maps=maps)

@app.route('/select_map', methods=['POST'])
def select_map():
    """Handle map selection and initialize battle"""
    map_id = request.form.get('map_id')
    if map_id == 'random':
        import random
        maps = get_all_maps()
        map_id = str(random.choice(list(maps.keys())))
    
    session['selected_map'] = get_all_maps()[map_id]
    
    # Initialize battle state
    session['player_hp'] = session['player_pokemon']['hp']
    session['ai_hp'] = session['ai_pokemon']['hp']
    session['battle_log'] = []
    session['turn'] = 'player'  # Player goes first
    session['round_number'] = 1
    
    return redirect(url_for('battle'))

@app.route('/battle')
def battle():
    """Main battle screen"""
    if 'player_pokemon' not in session or 'ai_pokemon' not in session:
        return redirect(url_for('player_selection'))
    
    # Check if battle is over
    if session.get('player_hp', 0) <= 0 or session.get('ai_hp', 0) <= 0:
        return redirect(url_for('game_over'))
    
    return render_template('battle.html',
                         player_pokemon=session['player_pokemon'],
                         ai_pokemon=session['ai_pokemon'],
                         player_hp=session.get('player_hp'),
                         ai_hp=session.get('ai_hp'),
                         selected_map=session.get('selected_map'),
                         battle_log=session.get('battle_log', []),
                         turn=session.get('turn'),
                         round_number=session.get('round_number', 1))

@app.route('/player_action', methods=['POST'])
def player_action():
    """Handle player's battle action"""
    if session.get('turn') != 'player':
        flash('It\'s not your turn!', 'warning')
        return redirect(url_for('battle'))
    
    action = request.form.get('action')
    player_pokemon = session['player_pokemon']
    ai_pokemon = session['ai_pokemon']
    battle_log = session.get('battle_log', [])
    
    if action == 'defend':
        battle_log.append(f"{player_pokemon['name']} is defending! Defense increased.")
        session['player_defending'] = True
    else:
        # Attack action
        attack_index = int(action.replace('attack_', ''))
        attack = player_pokemon['attacks'][attack_index]
        
        damage = calculate_damage(attack['power'], player_pokemon['strength'])
        if session.get('ai_defending', False):
            damage = max(1, damage // 2)  # Defending reduces damage by half
            battle_log.append(f"{ai_pokemon['name']} is defending! Damage reduced.")
        
        session['ai_hp'] = max(0, session['ai_hp'] - damage)
        battle_log.append(f"{player_pokemon['name']} used {attack['name']}! Dealt {damage} damage.")
        
        session['ai_defending'] = False  # Reset AI defending status
    
    session['battle_log'] = battle_log
    session['turn'] = 'ai'
    
    # Check if AI is defeated
    if session['ai_hp'] <= 0:
        battle_log.append(f"{ai_pokemon['name']} fainted! {player_pokemon['name']} wins!")
        session['battle_log'] = battle_log
        session['winner'] = 'player'
        return redirect(url_for('game_over'))
    
    return redirect(url_for('ai_turn'))

@app.route('/ai_turn')
def ai_turn():
    """Process AI's turn"""
    if session.get('turn') != 'ai':
        return redirect(url_for('battle'))
    
    player_pokemon = session['player_pokemon']
    ai_pokemon = session['ai_pokemon']
    battle_log = session.get('battle_log', [])
    
    # Get AI action
    ai_action = get_ai_action(ai_pokemon, session['player_hp'], session['ai_hp'])
    
    if ai_action['type'] == 'defend':
        battle_log.append(f"{ai_pokemon['name']} is defending! Defense increased.")
        session['ai_defending'] = True
    else:
        # AI attacks
        attack = ai_action['attack']
        damage = calculate_damage(attack['power'], ai_pokemon['strength'])
        
        if session.get('player_defending', False):
            damage = max(1, damage // 2)  # Defending reduces damage by half
            battle_log.append(f"{player_pokemon['name']} is defending! Damage reduced.")
        
        session['player_hp'] = max(0, session['player_hp'] - damage)
        battle_log.append(f"{ai_pokemon['name']} used {attack['name']}! Dealt {damage} damage.")
        
        session['player_defending'] = False  # Reset player defending status
    
    session['battle_log'] = battle_log
    session['turn'] = 'player'
    session['round_number'] = session.get('round_number', 1) + 1
    
    # Check if player is defeated
    if session['player_hp'] <= 0:
        battle_log.append(f"{player_pokemon['name']} fainted! {ai_pokemon['name']} wins!")
        session['battle_log'] = battle_log
        session['winner'] = 'ai'
        return redirect(url_for('game_over'))
    
    return redirect(url_for('battle'))

@app.route('/game_over')
def game_over():
    """Game over screen"""
    winner = session.get('winner', 'unknown')
    player_pokemon = session.get('player_pokemon', {})
    ai_pokemon = session.get('ai_pokemon', {})
    battle_log = session.get('battle_log', [])
    
    return render_template('game_over.html',
                         winner=winner,
                         player_pokemon=player_pokemon,
                         ai_pokemon=ai_pokemon,
                         battle_log=battle_log)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
