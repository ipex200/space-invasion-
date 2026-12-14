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
#this tunctions allows us to delete entity that are beyond the screen
def entity_control(etype):
   global bullet_list
   partial_bullet_list = []
   if etype=="bullet":
      for bullet in bullet_list: 
         if bullet.get_y()!=0:
            partial_bullet_list.append(bullet)
      bullet_list=partial_bullet_list
#this function checks wethear the currently pressed key is up or down 
def is_key_down(key):
   return bool(ctypes.windll.user32.GetAsyncKeyState(key)& mask)
#this function allows us to increment the position of every single bullet in memory
def make_bullet_go_up():
    for bullet in bullet_list:
        bullet.change_pos_y(-1)
#main game variables
board=[]
running= True
left= 37
right = 39
space_bar=32
mask= 0b1000_0000_0000_0000
width = 50 
height = 25
frame_count=0
last_shot_at_frame_no=0
# these classes controls all the things that appears on screen exept for the board
bullet_list=[]
class automatic_moving_entities:
   def __init__(self, sprite,x_pos,y_pos):
      self.sprite= sprite
      self.x_pose= x_pos
      self.y_pose= y_pos
      self.x_pose%=width
      self.y_pose%= height
   def change_pos_y(self,y_change):
      self.y_pose+=y_change
      self.y_pose%=height

   def get_x(self):
       return self.x_pose
   def get_y(self):
       return self.y_pose
   
class player:
    def __init__(self,sprite,Do_change_x=True):
      self.sprite= sprite
      self.pos_x=int((width - len(self.sprite))/2)
      self.pos_y=22

      self.Do_change_x=Do_change_x
    
    def change_pos_x(self,x_change):
        if self.Do_change_x==True:
            self.pos_x+=x_change
            self.pos_x%=width
    def get_x(self):
        return self.pos_x
    def get_y(self):
        return self.pos_y
       
   #everytime the position of the player is updated in memory it will also update the position
   #of every single entity on screen at the same time 
    def update_player_pos_on_board(self):
       reset_board()
       for i in range(len(self.sprite)):
          board[self.pos_y][(self.pos_x+i)%width]=self.sprite[i]
       for bullet in bullet_list:
           board[bullet.get_y()][bullet.get_x()]=bullet.sprite
       
#player set up
space_ship= player(sprite= "|ooo<!>ooo|")

#game loop
print("launched")

while running:
   frame_count+=1
   #clear the screen of the old frame 
   clear_screen()
   # make player do actions based on wheather certain keys are preseed
   if is_key_down(left)== True:
      space_ship.change_pos_x(x_change= -1)
   if is_key_down(right)== True:
         space_ship.change_pos_x(x_change= 1)
   if is_key_down(space_bar) and (frame_count-last_shot_at_frame_no)>3:
      last_shot_at_frame_no=frame_count
      bullet_list.append(automatic_moving_entities(x_pos= space_ship.get_x()+5,y_pos=space_ship.get_y()-1,sprite="A"))#the pos_x +5 is to put it in the middle of the spaceship
   if is_key_down(ord("Q"))== True:
      print('GAME CLOSED')
      break
   
   #draw the board at each iteration 
   space_ship.update_player_pos_on_board()

   draw_board(board)
   entity_control("bullet")
   make_bullet_go_up()
   time.sleep(1/80)