from contants import *
from game import *
from Module import *

class Game():
    def __init__(self):
        #默认
        self.is_game_over=False
        self.score=0
        self.new_dir=None
        #pygame初始化
        pygame.init()
        #屏幕设置
        self.screen=pygame.display.set_mode((screen_width,screen_height))

        #设置图标
        icon=pygame.image.load("res/icon.png")
        pygame.display.set_icon(icon)
        #设置标题
        pygame.display.set_caption("贪吃蛇大作战V1.0")
        #设置背景
        Bg=pygame.image.load("res/bg.png")#提取背景图
        self.Bg=pygame.transform.scale(Bg,(screen_width,screen_height))#拉伸背景图尺寸到屏幕尺寸
        
    def show_text(self, text, font_name,font_size, color, x, y):
        font = pygame.font.SysFont(font_name, font_size)   # 创建字体对象
        text_surface = font.render(text, True, color)  # 渲染文字
        self.screen.blit(text_surface, (x, y))  # 绘制到屏幕
        
    def start(self): 
        snack=Snack()
        food = Food(snack.body)
                 
        while True:
            #(1) 事件检测
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.quit_game()
                    
                elif event.type == pygame.KEYDOWN:
                    print("按下了:",event.key)
                    if event.key  in (pygame.K_UP , pygame.K_DOWN , pygame.K_LEFT , pygame.K_RIGHT):                       
                      self.new_dir=event.key                                                                  
                    if self.is_game_over :
                        if event.key ==pygame.K_q :
                            self.quit_game()   
                        else :
                            snack=Snack()
                            food = Food(snack.body)
                            self.is_game_over=False
                            self.score=0
                    elif event.key == pygame.K_ESCAPE:
                        self.quit_game() 
                        
            if self.new_dir is not  None:            
                snack.update_direction(self.new_dir)                                                                                             
            #(2) 处理逻辑
            
            Snack_head = snack.body[0]
            if Snack_head==food.food_node:
                print("吃到食物")
                food.random_food(snack.body)
                #增加蛇的长度
                # tail=snack.body[-1].copy()#复制最后一节身体
                # snack.body.append(tail)#添加到身体末尾
                snack.grow()
                self.score+=1
             
            #碰撞到墙壁
            if Snack_head.x<0 or Snack_head.x>=screen_width \
               or Snack_head.y<0 or Snack_head.y>=screen_height:
                   self.is_game_over=True
            elif Snack_head  in snack.body[1:]:
                self.is_game_over=True
                              
            #(3) 图像渲染
            #将图像贴上
            self.screen.blit(self.Bg,(0,0))
            #网格线
            for x in range(0,screen_width,Block_Size):
                pygame.draw.line(self.screen,color_line,(x,0),(x,screen_height))
            for y in range(0,screen_height,Block_Size):
                pygame.draw.line(self.screen,color_line,(0,y),(screen_width,y))
                    
            #蛇的身体
                
            ''' pygame.draw.rect(screen,color_Body,(5*Block_Size,Block_Size,Block_Size,Block_Size),border_radius=3)   
                pygame.draw.rect(screen,color_Body,(4*Block_Size,Block_Size,Block_Size,Block_Size),border_radius=3)   
                pygame.draw.rect(screen,color_Body,(3*Block_Size,Block_Size,Block_Size,Block_Size),border_radius=3)
            '''
            snack.Draw(self.screen)   
            
            #食物
            #pygame.draw.rect(screen,color_Food,(8*Block_Size,4*Block_Size,Block_Size,Block_Size),border_radius=3)   
            food.draw(self.screen)
            
            #绘制FPS(速度)
            FPS=clock.get_fps()
            self.show_text("FPS:{:.2f}".format(FPS),"simhei",30,color_Font,450,0)
            #绘制得分
            self.show_text("Score:{}".format(self.score),"simhei",30,color_Font,0,0)
            #判断是否游戏结束
            if self.is_game_over==False:
                snack.move()
            if self.is_game_over:
               self.show_text("游戏结束","simhei",50,color_Font,200,200) 
               self.show_text("得分:{}".format(self.score),"simhei",30,color_Font,200,300) 
               self.show_text("按任意键重新开始","simhei",30,color_Font,200,350) 
               self.show_text("按Q退出游戏","simhei",30,color_Font,200,400) 
                   
            #刷新屏幕
            pygame.display.flip()
            #(4) 速度限制fps
            clock.tick(10+self.score * 0.4)

    def quit_game(self):
        print("退出游戏!")
        pygame.display.quit()
        exit(0)