from contants import *
from game import *
from Module import *
import random

class Snack:
    def __init__(self):
            self.body =[           
                pygame.Rect(5*Block_Size,Block_Size,Block_Size,Block_Size),
                pygame.Rect(4*Block_Size,Block_Size,Block_Size,Block_Size),
                pygame.Rect(3*Block_Size,Block_Size,Block_Size,Block_Size),             
            ]
            self.direction=pygame.K_RIGHT  # 0:上 1:右 2:下 3:左            
            snack_head=pygame.image.load("res/head-red.png")#提取头部图
            self.head=pygame.transform.scale(snack_head,(Block_Size,Block_Size))#拉伸头部图尺寸到Block_Size尺寸
            for _ in range(10):
                self.grow()        
                
    def Draw(self,screen):
        head=pygame.transform.rotate(self.head,HEAD_DIRECTION[self.direction])#旋转头部图
        for node in self.body[1:]:#从身体的第二个开始遍历
            pygame.draw.rect(screen,color_Body,node,border_radius=3)
  
        screen.blit(head,(self.body[0].x,self.body[0].y))#贴上头部图

    def update_direction(self,new_Direction):
        LR=(pygame.K_UP,pygame.K_DOWN)
        UD=(pygame.K_LEFT,pygame.K_RIGHT)
        
        if new_Direction in LR and self.direction in LR:
            return
        elif new_Direction in UD and self.direction in UD:
            return 
        self.direction=new_Direction
        
    def move(self):
     
        new_node=self.body[0].copy()#复制一份
        New_Direct=Direction[self.direction]
        new_node.x+=New_Direct[0]
        new_node.y+=New_Direct[1]
        
        if new_node.x <0 :
            new_node.x=screen_width-Block_Size
        elif new_node.x >=screen_width :
            new_node.x=0
        if new_node.y <0 :
            new_node.y=screen_height-Block_Size
        elif new_node.y >=screen_height :
            new_node.y=0
               
        self.body.insert(0,new_node)#复制到身体的前一格
        self.body.pop()#默认清除最后身体一格
    def grow(self):
        Temp=self.body[-1].copy()    
        self.body.append(Temp)
        
class Food:
    def __init__(self, snake_body):
        # 创建一个随机位置的食物
        self.food_node = self._generate_random(snake_body)

    def _generate_random(self, snake_body):
        """生成一个不与蛇身重叠的随机位置"""
        while True:
            x = random.randint(0, (screen_width - Block_Size) // Block_Size) * Block_Size
            y = random.randint(0, (screen_height - Block_Size) // Block_Size) * Block_Size
            rect = pygame.Rect(x, y, Block_Size, Block_Size)
            if rect not in snake_body:
                return rect

    def random_food(self, snake_body):
        """重新生成食物位置"""
        self.food_node = self._generate_random(snake_body)

    def draw(self, screen):
        pygame.draw.rect(screen, color_Food, self.food_node, border_radius=3)
