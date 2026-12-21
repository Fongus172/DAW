"""Simulación en píxeles lógicos y segundos. No depende de Qt."""
from random import Random

STEP = 1 / 120
GRAVITY = 1800
BRAKE = 1550


def clamp(x, low, high):
    return max(low, min(x, high))


class Pet:
    def __init__(self, width, height, scale=3, seed=None):
        self.rng = Random(seed)
        self.x, self.h = width * .32, 0.
        self.speed = self.vertical = self.stride = 0.
        self.direction = 1
        self.fit(width, height, scale)
        self.enter('hello', 1.4)

    def fit(self, width, height, scale):
        self.scale = scale
        self.left = min(width / 2, 20 * scale)
        self.right = width - self.left
        self.ceiling = max(0, height - 44 * scale)
        self.place(self.x, self.h)

    def place(self, x, h):
        self.x = clamp(x, self.left, self.right)
        self.h = clamp(h, 0, self.ceiling)

    def enter(self, state, duration=0):
        self.state, self.age, self.duration = state, 0., duration

    def idle(self):
        self.speed = 0
        self.enter('idle', self.rng.uniform(1.6, 4.5))

    def go(self, fast=False, inward=False):
        if not inward and (self.space < 90 or (fast and self.space < (self.right-self.left)/2)):
            self.after_turn = fast
            self.enter('turn', .24)
            return
        self.target = self.x + self.direction * self.space * (
            1 if fast or self.rng.random() < .35 else self.rng.uniform(.36, .92))
        self.top = 820 if fast else self.rng.choice([105, 165, 310, 520, 760])
        self.stride = 0
        self.enter('move')

    @property
    def space(self):
        return self.right-self.x if self.direction == 1 else self.x-self.left

    def hold(self):
        self.speed = self.vertical = 0
        self.enter('held')

    def jump(self, drop=False):
        if not drop:
            self.vertical = min(890, (2*GRAVITY*(self.ceiling-self.h))**.5)
            if self.speed < 1:
                if self.space < 140:
                    self.direction *= -1
                self.speed = min(205, self.space)
        else:
            self.vertical = self.speed = 0
        self.enter('fall' if drop else 'jump')

    def tick(self, dt):
        self.age += dt
        s = self.state
        if s == 'held':
            return
        if s in ('jump', 'fall'):
            self.h += self.vertical*dt - .5*GRAVITY*dt*dt
            self.vertical -= GRAVITY*dt
            if self.h >= self.ceiling:
                self.h, self.vertical = self.ceiling, min(self.vertical, 0)
            if self.space <= self.speed*dt:
                self.speed *= .4
                self.direction *= -1
            self.place(self.x+self.direction*self.speed*dt, self.h)
            if self.h <= 0 and self.vertical <= 0:
                self.vertical = 0
                if self.speed > 240 and self.space > 120:
                    self.go(inward=True)
                else:
                    self.speed = 0
                    self.enter('land', .16)
            return
        if s in ('move', 'brake'):
            distance = min(self.space, (self.target-self.x)*self.direction)
            if distance <= .5:
                self.speed = 0
                if self.space < 1:
                    self.enter('push', self.rng.uniform(.65, 1.4))
                else:
                    self.idle()
                return
            # Limitar la velocidad por la distancia necesaria para detenerse.
            limit = (2*BRAKE*distance)**.5
            if s == 'move' and limit <= self.speed and self.speed > 225:
                self.enter('brake')
            self.speed = min(limit, self.speed+1100*dt, max(self.top,self.speed-BRAKE*dt))
            travel = min(distance, self.speed*dt)
            self.x += travel*self.direction
            self.stride += travel / self.scale
            return
        if self.age < self.duration:
            return
        if s == 'turn':
            self.direction *= -1
            self.go(self.after_turn, inward=True)
        elif s == 'push':
            self.after_turn = False
            self.enter('turn', .24)
        elif s == 'idle':
            choice = self.rng.choice(['go']*6 + ['look', 'rest', 'jump', 'hello', 'victory'])
            if choice == 'go':
                self.go()
            elif choice == 'jump':
                self.jump()
            else:
                self.enter(choice, self.rng.uniform(1.5, 2.8))
        else:
            self.idle()
