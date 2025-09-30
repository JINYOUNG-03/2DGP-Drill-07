from pico2d import *
import random

#1 객체를 도출 -추상화
#2 속성을 도출 -추상화
#3 행위를 도출
#4 객체를 구현
# Game object class here

class Boy:
    def __init__(self):
        self.x = random.randint(100,700)
        self.frame=random.randint(0,7)
        self.image = load_image('run_animation.png')

    def update(self):
        self.x += 5
        self.frame = (self.frame+1)%8
        pass

    def draw(self):
        self.image.clip_draw(self.frame*100,0,100,100,self.x,90)
        pass


class Grass:
    def __init__(self):
        self.image  = load_image('grass.png')
    def update(self): #객체의 상호 작용, 행위
        pass
    def draw(self):
        self.image.draw(400, 30)
        pass


def handle_events():
    global running
    events = get_events()
    for event in events:
        if event.type == SDL_QUIT:
            running = False
        elif event.type == SDL_KEYDOWN and event.key == SDLK_ESCAPE:
            running = False

def reset_world():

    global running
    running = True
    #객체들을 생성
    global grass
    grass = Grass()

    global team
    team = [Boy() for _ in range(11)]




open_canvas()

reset_world()

def update_world():
    grass.update()
    for boy in team:
        boy.update()
    pass

def render_world():
    clear_canvas()
    grass.draw()
    for boy in team:
        boy.draw()
    update_canvas()

while running:
    handle_events() #사용자 입력 처리
    update_world() #객체들의 상호작용을 시뮬레이션, 계산
    render_world() #객체들의 모습을 그린다
    delay(0.05)


close_canvas()
