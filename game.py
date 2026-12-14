import time
import ctypes
#these functions work together to display the game in the termin
kernel32= ctypes.windll.kernel32
kernel32.SetConsoleMode(kernel32.GetStdHandle(-11),7)

def clear_screen():
   print("\033[H\033[J",end="",flush=True)
def reset_board():
   board.clear()
   for i in range(0,height):
        board.append([])
        for j in range(0,width):
            board[i].append(".")
def draw_board(board):
    # build the whole frame as one string, then print once
    frame = "\n".join(" ".join(row) for row in board)
    print(frame, flush=True)
#this function checks wethear the currently pressed key is up or down 
def is_key_down(key):
   return bool(ctypes.windll.user32.GetAsyncKeyState(key)& mask)
#main game variables
board=[]
running= True
left= 37
right = 39
space_bar=32
mask= 0b1000_0000_0000_0000
width = 50 
height = 25
# these classes controls all the things that appears on screen exept for the board

class player:
    def __init__(self,sprite, Do_change_x=True):
      self.sprite= sprite
      self.pos_x=int((width - len(self.sprite))/2)
      self.pos_y=22
      self.Do_change_x=Do_change_x
    
    def change_pos(self,x_change):
        if self.Do_change_x==True:
            self.pos_x+=x_change
            self.pos_x%=width
    def update_player_pos_on_board(self):
       reset_board()
       for i in range(len(self.sprite)):
          board[self.pos_y][(self.pos_x+i)%width]=self.sprite[i]
          
       
#player set up
space_ship= player(sprite= "|ooo<!>ooo|")

#game loop
print("launched")
while running:
 
   #draw the board at each iteration 
   space_ship.update_player_pos_on_board()
   clear_screen()
   draw_board(board)
   # make player do actions based on wheather certain keys are preseed
   if is_key_down(left)== True:
      space_ship.change_pos(x_change= -1)
   if is_key_down(right)== True:
         space_ship.change_pos(x_change= 1)
   if is_key_down(ord("Q"))== True:
      
      print('GAME CLOSED')
      break
   
   time.sleep(1/80)
