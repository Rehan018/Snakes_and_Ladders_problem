import random
import pandas as pd

def play_snakes_and_ladder(grid_size: int=4) ->pd.DataFrame:
  players = ["players 1", "players 2", "players 3", "players 4"]
  max_position = grid_size * grid_size
  dice_history={player: [] for player in players}
  position_history={player: [] for player in players}
  current_position={player: 0 for player in players}
  win_status={player: 0 for player in players}
  
  winner_found= False
  
  while not winner_found:
    for player in players:
      roll = random.randint(1,6)
      dice_history[player].append(roll)
      
      new_position=current_position[player]+roll
      
      #invalid move if beyond the maximum position
      if new_position>max_position:
        new_position=current_position[player]
        
      current_position[player]=new_position
      position_history[player].append(new_position)
      
      if new_position==max_position:
        win_status[player] = 1
        winner_found= True
        break
      
  data={
    "players":players,
    "Dice Roll History":[",".join(map(str,dice_history[player])) for player in players],
    "Position History":[",".join(map(str,position_history[player])) for player in players],
    "Win Status":[win_status[player] for player in players]
  }
  
  df= pd.DataFrame(data)
  print(f"\nGrid Size: {grid_size}")
  print(df.to_string(index=False))
  
play_snakes_and_ladder(6)