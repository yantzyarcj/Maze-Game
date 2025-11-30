from pygame import *
back = (119,210,223)
win_width = 700
win_height = 500
window = display.set_mode((win_width, win_height))
display.set_caption('My First Game')
run = True
class GameSprite(sprite.Sprite):
    def __init__(self,picture,x,y,w,h):
        super().__init__()
        self.image=transform.scale(image.load(picture),(w,h))
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
    def reset(self):
        window.blit(self.image,(self.rect.x,self.rect.y))
class Player(GameSprite):
    def __init__(self, player_image, player_x, player_y, size_x, size_y, player_x_speed, player_y_speed):
        GameSprite.__init__(self, player_image, player_x, player_y,size_x, size_y)
        self.x_speed = player_x_speed
        self.y_speed = player_y_speed
    def update(self):
       if Player.rect.x <= win_width-80 and Player.x_speed > 0 or Player.rect.x >= 0 and Player.x_speed < 0:
         self.rect.x += self.x_speed
       platforms_touched = sprite.spritecollide(self, barriers, False)
       if self.x_speed > 0:
           for p in platforms_touched:
               self.rect.right = min(self.rect.right, p.rect.left)
       elif self.x_speed < 0:
           for p in platforms_touched:
               self.rect.left = max(self.rect.left, p.rect.right)
       if Player.rect.y <= win_height-80 and Player.y_speed > 0 or Player.rect.y >= 0 and Player.y_speed < 0:
         self.rect.y += self.y_speed
       platforms_touched = sprite.spritecollide(self, barriers, False)
       if self.y_speed > 0:
           for p in platforms_touched:
               self.y_speed = 0
               if p.rect.top < self.rect.bottom:
                   self.rect.bottom = p.rect.top
       elif self.y_speed < 0:
           for p in platforms_touched:
               self.y_speed = 0
               self.rect.top = max(self.rect.top, p.rect.bottom)
class Enemy(GameSprite):
    def __init__(self, player_image, player_x, player_y, size_x, size_y, player_speed):
        GameSprite.__init__(self, player_image, player_x, player_y,size_x, size_y)
        self.speed = player_speed
    def update(self):
        if self.rect.x<=420:
            self.side = "right"
        if self.rect.x>=win_width - 85:
            self.side = "left"
        if self.side == "left":
            self.rect.x -= self.speed
        else:
            self.rect.x += self.speed
barriers = sprite.Group()
wall_1 = GameSprite('Wall  2.png',win_width/2-win_width/3, win_height/2,300,50)
wall_2 = GameSprite("Wall 1.png",370,100,50,400)
barriers.add(wall_1)
barriers.add(wall_2)
Player = Player('Player.png',5,320,80,80,0,0)
Enemy = Enemy('Enemy.png',win_width-80,180,80,80,2)
Finish = GameSprite('Finish.png',win_width-85,win_height-100,80,80)
keys = {K_LEFT:(-5,0), K_RIGHT:(5,0), K_UP:(0,-5), K_DOWN:(0,5)}
Health = 3
finish = False
while run:
    if not finish:
        time.delay(50)
        window.fill(back)
        wall_1.reset()
        wall_2.reset()
        Player.reset()
        Player.update()
        Enemy.reset()
        Finish.reset()
        Enemy.update()
        if sprite.collide_rect(Player, Finish):
            img = image.load('Victory.jpg')
            d = img.get_width() // img.get_height()
            window.fill((255, 255, 255))
            window.blit(transform.scale(img, (win_height * d, win_height)), (90, 0))
            finish = True
        if sprite.collide_rect(Player, Enemy):
            # img = image.load('Defeat.png')
            # d = img.get_width() // img.get_height()
            # window.fill((255, 255, 255))
            # window.blit(transform.scale(img, (win_height * d, win_height)), (90, 0))
            Player.rect.x = 5
            Player.rect.y = 320
            Health -= 1
            if Health == 0:
                img = image.load('Defeat.png')
                d = img.get_width() // img.get_height()
                window.fill((255, 255, 255))
                window.blit(transform.scale(img, (win_height * d, win_height)), (90, 0))
                finish = True
    for e in event.get():
        if e.type == quit:
            run = False 
        elif e.type in (KEYDOWN, KEYUP):
            speed = 0 if e.type == KEYUP else 1
            if e.key in keys:
                Player.x_speed = keys[e.key][0]*speed
                Player.y_speed = keys[e.key][1]*speed
    display.update()
