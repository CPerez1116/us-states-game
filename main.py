import turtle
import pandas

# Set up the screen
screen = turtle.Screen()
screen.title("U.S. States Game")          # Window title
image = "blank_states_img.gif"            # Background image of the U.S.
screen.addshape(image)
turtle.shape(image)                        # Set the image as the turtle shape

# Load state data from CSV file
data = pandas.read_csv("50_states.csv")    # CSV contains state names and coordinates
all_states = data.state.to_list()          # Convert state names to a list
guessed_states = []                         # List to keep track of correct guesses

# Main game loop
while len(guessed_states) < 50:
    # Prompt user to guess a state
    answer_state = screen.textinput(
        title=f"{len(guessed_states)}/50 States Correct",
        prompt="What's another state's name?"
    ).title()  # Capitalize first letters for matching

    # Exit condition
    if answer_state == "Exit":
        # Create a list of states not yet guessed
        missing_states = [state for state in all_states if state not in guessed_states]
        # Save missing states to a CSV for future learning
        new_data = pandas.DataFrame(missing_states)
        new_data.to_csv("states_to_learn.csv")
        break

    # Check if the guessed state is correct
    if answer_state in all_states:
        guessed_states.append(answer_state)   # Add to guessed list
        t = turtle.Turtle()                   # Create a new turtle to write state name
        t.hideturtle()                        # Hide turtle cursor
        t.penup()                              # Don't draw lines
        state_data = data[data.state == answer_state]  # Get coordinates of the state
        t.goto(int(state_data.x), int(state_data.y))  # Move turtle to state coordinates
        t.write(answer_state)                 # Write state name on the map
