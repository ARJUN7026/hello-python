import turtle
import random
import time

screen = turtle.Screen()
screen.title("Simple Car Game")
screen.bgcolor("gray")
screen.setup(width=400, height=600)
screen.tracer(0)

# Player car
car = turtle.Turtle()
car.shape("square")
car.color("blue")
car.shapesize(stretch_wid=1.5, stretch_len=1)
car.penup()
car.goto(0, -230)

# Falling obstacle
obstacle = turtle.Turtle()
obstacle.shape("square")
obstacle.color("red")
obstacle.shapesize(stretch_wid=1.5, stretch_len=1)
obstacle.penup()
obstacle.goto(random.randint(-150, 150), 280)

score = 0
game_over = False

def move_left():
    if car.xcor() > -160:
        car.setx(car.xcor() - 25)

def move_right():
    if car.xcor() < 160:
        car.setx(car.xcor() + 25)

screen.listen()
screen.onkeypress(move_left, "Left")
screen.onkeypress(move_right, "Right")

while not game_over:
    screen.update()
    obstacle.sety(obstacle.ycor() - 5)

    # Obstacle passed the player
    if obstacle.ycor() < -300:
        obstacle.goto(random.randint(-150, 150), 280)
        score += 1

    # Collision check
    if car.distance(obstacle) < 30:
        game_over = True

    time.sleep(0.02)

message = turtle.Turtle()
message.hideturtle()
message.color("white")
message.write(
    f"Game Over! Score: {score}",
    align="center",
    font=("Arial", 20, "bold")
)

screen.mainloop()
