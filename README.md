# 🇺🇸 U.S. States Game (Python)

A fun and educational Python game that helps users **learn all 50 U.S. states**.  
Using the Turtle graphics library, players can guess states on a blank U.S. map and track their progress.

This project is a **practice project for junior Python developers**, focusing on data handling, user input, and using external libraries.

---

## 🚀 Features
- Interactive guessing game for all 50 U.S. states  
- Displays correct guesses on a U.S. map in real-time  
- Tracks progress and shows number of correct states  
- Saves states you haven’t guessed yet to a CSV for future practice  
- Built with **Turtle graphics** and **Pandas** for data management  

---

## 🛠️ How to Run
1. Clone the repository:

```bash
git clone https://github.com/your-username/us-states-game.git
cd us-states-game
```
2. Ensure you have the required files:

blank_states_img.gif (map image)

50_states.csv (CSV with state names and coordinates)

3. Run the Python script:
```
python main.py
```
4. Follow the on-screen prompts:

Enter state names one by one

Type Exit to quit and save states you haven’t guessed

📖 Example Usage
Title: 5/50 States Correct
Prompt: What's another state's name? 
User types: Texas
Texas appears on the map at the correct location


If the user types Exit:

Generates a file 'states_to_learn.csv' with states not yet guessed

📚 What I Learned

How to use Turtle graphics for interactive visualization

Handling CSV data with Pandas

Managing user input and validating guesses

Creating dynamic visual feedback for learning applications

Importance of clear code and comments for readability

✨ Future Improvements

Add hints or multiple choice options

Highlight state borders or regions on the map

Add timer or scoring system for challenge

Make it fully scalable for other countries or regions
