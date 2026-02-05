import pygame


#时钟
clock=pygame.time.Clock()
#颜色
color_line=(150,150,150)#网格线,灰色
color_Body=(255,255,255)#身体,白色
color_Food=(0,255,0)#食物,绿色
color_Font=(0,0,255)#字体颜色,蓝色
#屏幕的宽和高
screen_width=640
screen_height=480
#网格宽高
Block_Size=20

#方向字典
Direction={
    pygame.K_UP:(0,-Block_Size),
    pygame.K_RIGHT:(Block_Size,0),
    pygame.K_DOWN:(0,Block_Size),
    pygame.K_LEFT:(-Block_Size,0),           
} 
HEAD_DIRECTION={
        pygame.K_DOWN:0,
        pygame.K_LEFT:-90,
        pygame.K_UP:-180,
        pygame.K_RIGHT:-270,
    }
