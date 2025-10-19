import pgzrun
import random

WIDTH=500 
HEIGHT=500 
score=0
TITLE="cat and mouse"

cat=Actor("cat")
rat=Actor("rat")

def c_and_m_pos(): 
  cat.x=(50)
  cat.y=(50) 

  rat.x=(random.randint(50,450))
  rat.y=(random.randint(50,450))




def draw():
  screen.fill(color=(67,167,167))
  cat.draw()
  rat.draw()
  screen.draw.text("score:{}".format(score),center=(250,50),fontsize=67)
  if gameover==True:
    screen.fill('blue')
    screen.draw.text("score:{}".format(score),center=(250,250),fontsize=41)






def update():
  global score
  if keyboard.left:
    cat.x=cat.x-5

  if keyboard.right:
    cat.x=cat.x+5

  if keyboard.up:
    cat.y=cat.y-5

  if keyboard.down:
    cat.y=cat.y+5


  if cat.colliderect(rat):
    rat.x=(random.randint(50,450))
    rat.y=(random.randint(50,450))
    score=score+10

gameover=False

def time_up():
  global gameover
  gameover=True

c_and_m_pos()
clock.schedule(time_up,10)
pgzrun.go()


