#!/usr/bin/python

# This is statement is required by the build system to query build info
if __name__ == '__build__':
    raise Exception

import sys
import glfw
from OpenGL.GL import *
import random
import time

try:
    from OpenGL.GLUT import *
    from OpenGL.GL import *
    from OpenGL.GLU import *
except BaseException:
    print('''
ERROR: PyOpenGL not installed properly.
        ''')
    sys.exit()


userInput = input("Press 1 for Rain and 2 for Snow: ")
while userInput != "1" and userInput != "2":
    userInput = input("Press 1 for Rain and 2 for Snow: ")

if(userInput == "1"):
    color1 = 0.2
    color2 = 0.4
    color3 = 1.0
    g = 9.8
    seconds = 5.0
    xF = 0.5
    yF = 0.3
elif(userInput == "2"):
    color1 = 1.0
    color2 = 1.0
    color3 = 1.0
    g = 0.8
    seconds = 15.0
    xF = 0.1
    yF = 0.1


class Particle:
    def __init__(self):
        self.reset()

    def reset(self):
        self.x = random.uniform(-1.0, 1.0)
        self.y = 1.0
        self.vx = random.uniform(-0.1, 0.1)
        self.vy = random.uniform(-0.3, 0.0)
        self.lifespan = seconds

    def update(self, dt, floorY, windForce):
        self.vx += windForce * dt  # Apply Wind
        self.vy -= g * dt         # Apply Gravity

        self.x += self.vx * dt
        self.y += self.vy * dt
        self.lifespan -= dt

        # Bounce once it hits the floor
        if self.y <= floorY:
            self.y = floorY
            self.vy = -self.vy * yF 
            self.vx *= xF  

        if self.lifespan <= 0.0 or (abs(self.vy) < 0.05 and self.y <= floorY + 0.01):
            self.reset()

def init_particles(count):
    return [Particle() for _ in range(count)]

def createParticles(particles):
    glBegin(GL_POINTS)
    glColor3f(color1, color2, color3) 
    for p in particles:
        glVertex2f(p.x, p.y)
    glEnd()

def createFloor(floorY):
    glColor3f(0.3, 0.3, 0.3) 
    glBegin(GL_QUADS)
    glVertex2f(-1.0, floorY)
    glVertex2f(1.0, floorY)
    glVertex2f(1.0, -1.0)
    glVertex2f(-1.0, -1.0)
    glEnd()

def main():
    if not glfw.init():
        return

    window = glfw.create_window(800, 600, "Rain and Snow Simulation", None, None)
    if not window:
        glfw.terminate()
        return

    glfw.make_context_current(window)
    glPointSize(3.0)
    
    particles = init_particles(1000)
    last_time = time.time()
    floorY = -0.8 

    while not glfw.window_should_close(window):
        current_time = time.time()
        dt = current_time - last_time
        last_time = current_time

        wind_force = random.uniform(-10.0, 10.0)  # Random wind direction

        glClear(GL_COLOR_BUFFER_BIT)
        
        createFloor(floorY)

        for p in particles:
            p.update(dt, floorY, wind_force)
        createParticles(particles)

        glfw.swap_buffers(window)
        glfw.poll_events()

    glfw.terminate()

if __name__ == "__main__":
    main()
