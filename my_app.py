import streamlit as st
import random
from chatpot import gen_hint
import json
import os


# Path to the JSON file to store user data
user_data_file = 'user_data.json'
# Function to load user data from JSON file
def load_user_data():
    if os.path.exists(user_data_file):
        with open(user_data_file, 'r') as file:
            return json.load(file)
    return {}
# Function to save user data to JSON file
def save_user_data(users):
    with open(user_data_file, 'w') as file:
        json.dump(users, file)
# Function to handle user registration
def register_user(username, password):
    users = load_user_data()
    if username in users:
        st.error("Username already exists. Please choose another one.")
    else:
        users[username] = password
        save_user_data(users)
        st.success("Registration successful! You can now log in.")
# Function to handle user login
def login_user(username, password):
    users = load_user_data()
    if username in users and users[username] == password:
        st.session_state.username= username
        st.success("Login successful🎉!")
        return True
    else:
        st.error("Invalid username or password.")
        return False
# Streamlit UI - Authentication
st.image(r"C:\Users\aesal\OneDrive\Desktop\Streamlit 1\scrambled word.jfif", width= 900)
st.title("🔐 User Authentication System")
# Option for login or registration
choice = st.radio("Choose an option", ["Login", "Register"])
username = st.text_input("Enter your username", placeholder= "Enter a unique username")
password = st.text_input("Enter your password", type="password", placeholder= "Enter a unique username" )
if choice == "Register":
    st.subheader("Create a new account")
    if st.button("Register"):
        if username and password:
            register_user(username, password)
        else:
            st.error("Please fill in both fields.")
elif choice == "Login":
    st.subheader("Log in to your account")
    if st.button("Login"):
        if username and password:
            if login_user(username, password):
                st.session_state.logged_in = True
                st.success("Login successful🎉!")
            else:
                st.error("Invalid username or password.")
        else:
            st.error("Please fill in both fields.")

# Only proceed with the game if the user is logged in
if "logged_in" in st.session_state and st.session_state.logged_in:

    st.markdown(f"""
        <h1 style='color: #4CAF50; text-align: center; font-weight: bold; font-size: 50px;'>
            Welcome Back, {st.session_state.username}! 
        </h1>
    """, unsafe_allow_html=True)
    
    st.header("Let's Start The Game! :sunglasses:")


    animals = ["lion", "elephant", "tiger", "giraffe", "zebra", "panda", "kangaroo", "koala", "dolphin", "wolf"]
    sports = ["soccer", "basketball", "tennis", "cricket", "baseball", "swimming", "volleyball", "rugby", "golf", "boxing"]
    plants = ["rose", "sunflower", "tulip", "oak", "pine", "cactus", "bamboo", "fern", "lavender", "orchid"]
    countries = ["United States", "Canada", "Brazil", "United Kingdom", "Germany", "France", "India",
                "China", "Australia", "South Africa"]




    categories =st.selectbox("Choose a Category! ", ["animals", "sports", "plants", "countries"] )


    #initialize SESSION STATE VARIABLES
    if "word" not in st.session_state:
        st.session_state.word = None
        st.session_state.guessed_correctly = False
        st.session_state.attempts = 0    #INITIALIZE THE ATTEMPS COUNTER
        st.session_state.game_over = False   #Track if the game is Over


    #st.subheader("Lets Start The Game! :sunglasses:")


    #INITIALIZE previous_category TRACKING
    if "previous_category" not in st.session_state:
        st.session_state.previous_category = None


    #RESET the wors and attemps when category changes
    if categories != st.session_state.previous_category:
        st.session_state.word = None
        st.session_state.guessed_correctly = False
        st.session_state.attempts = 0 #RESET ATTEMPS WHEN CATEGORY CHANGES
        st.session_state.game_over = False


    st.session_state.previous_category = categories


    if categories == "animals":
        with st.expander("Animal"):
            if st.session_state.word is None:
                st.session_state.word = random.choice(animals)
                actualword= st.session_state.word


            pick_word = list(st.session_state.word)


            random.shuffle(pick_word)
            scrambled_word = "".join(pick_word)
            #st.title(scrambled_word)


        # Display the scrambled word (large, colorful, centered)
            st.markdown(
                f"<h1 style='color:#ff6347; text-align:center;'>{scrambled_word}</h1>",
                unsafe_allow_html=True
            )


            guess = st.text_input(" :red[Guess the Animal]")
            if guess:
                st.session_state.attempts += 1  # Increment attempts
                if guess.lower() == st.session_state.word.lower() :
                    st.write("YOU ARE CORRECT :confetti_ball:")
                    st.balloons()
                    st.session_state.guessed_correctly = True
                    st.session_state.attempts = 0  # Reset attempts after correct guess
                    st.session_state.game_over = True
                


                elif st.session_state.attempts >= 3:  # Check if attempts limit reached
                    st.image("Game over 2.jpg", width= 500)
                    #st.header("Game Over ")
                    st.caption("Sorry! You've reached the maximum number of attempts.")
                    st.session_state.word = None  # Reset the word
                    st.session_state.game_over = True


                else:
                    st.warning("YOU HAVE 3 CHANCES ONLY")
                    st.subheader("Here is your hint💡", divider="blue")
                    hint = gen_hint(st.session_state.word)
                    st.success(hint)
                    st.write(f"Attempts: {st.session_state.attempts}")
                    




    elif categories == "sports":
        with st.expander("Sport"):
            if st.session_state.word is None:
                st.session_state.word = random.choice(sports)
                actualword= st.session_state.word


            pick_word = list(st.session_state.word)


            random.shuffle(pick_word)
            scrambled_word = "".join(pick_word)
            #st.title(scrambled_word)


        # Display the scrambled word (large, colorful, centered)
            st.markdown(
                f"<h1 style='color:#ff6347; text-align:center;'>{scrambled_word}</h1>",
                unsafe_allow_html=True
            )


            guess = st.text_input(" :red[Guess the Sport]")
            if guess:
                st.session_state.attempts += 1  # Increment attempts
                if guess.lower() == st.session_state.word.lower() :
                    st.write("YOU ARE CORRECT :confetti_ball:")
                    st.balloons()
                    st.session_state.guessed_correctly = True
                    st.session_state.attempts = 0  # Reset attempts after correct guess
                    st.session_state.game_over = True


                elif st.session_state.attempts >= 3:  # Check if attempts limit reached
                    st.image("Game over 2.jpg", width= 500)
                    #st.header("Game Over ")
                    st.caption("Sorry! You've reached the maximum number of attempts.")
                    st.session_state.word = None  # Reset the word
                    st.session_state.game_over = True


                else:
                    st.warning("YOU HAVE 3 CHANCES ONLY")
                    st.subheader("Here is your hint💡", divider="blue")
                    hint = gen_hint(st.session_state.word)
                    st.success(hint)
                    st.write(f"Attempts: {st.session_state.attempts}")




    elif categories == "plants":
        with st.expander("Plants"):
            if st.session_state.word is None:
                st.session_state.word = random.choice(plants)
                actualword= st.session_state.word


            pick_word = list(st.session_state.word)


            random.shuffle(pick_word)
            scrambled_word = "".join(pick_word)
            #st.title(scrambled_word)


        # Display the scrambled word (large, colorful, centered)
            st.markdown(
                f"<h1 style='color:#ff6347; text-align:center;'>{scrambled_word}</h1>",
                unsafe_allow_html=True
            )


            guess = st.text_input(" :red[Guess the Plant]")
            if guess:
                st.session_state.attempts += 1  # Increment attempts
                if guess.lower() == st.session_state.word.lower() :
                    st.write("YOU ARE CORRECT :confetti_ball:")
                    st.balloons()
                    st.session_state.guessed_correctly = True
                    st.session_state.attempts = 0  # Reset attempts after correct guess
                    st.session_state.game_over = True


                elif st.session_state.attempts >= 3:  # Check if attempts limit reached
                    st.image("Game over 2.jpg", width= 500)
                    #st.header("Game Over ")
                    st.caption("Sorry! You've reached the maximum number of attempts.")
                    st.session_state.word = None  # Reset the word
                    st.session_state.game_over = True


                else:
                    st.warning("YOU HAVE 3 CHANCES ONLY")
                    st.subheader("Here is your hint💡", divider="blue")
                    hint = gen_hint(st.session_state.word)
                    st.success(hint)
                    st.write(f"Attempts: {st.session_state.attempts}")



    elif categories == "countries":
        with st.expander("Country"):
            if st.session_state.word is None:
                st.session_state.word = random.choice(countries)
                actualword= st.session_state.word


            pick_word = list(st.session_state.word)


            random.shuffle(pick_word)
            scrambled_word = "".join(pick_word)
            #st.title(scrambled_word)


        # Display the scrambled word (large, colorful, centered)
            st.markdown(
                f"<h1 style='color:#ff6347; text-align:center;'>{scrambled_word}</h1>",
                unsafe_allow_html=True
            )


            guess = st.text_input(" :red[Guess the Country]")
            if guess:
                st.session_state.attempts += 1  # Increment attempts
                if guess.lower() == st.session_state.word.lower() :
                    st.write("YOU ARE CORRECT :confetti_ball:")
                    st.balloons()
                    st.session_state.guessed_correctly = True
                    st.session_state.attempts = 0  # Reset attempts after correct guess
                    st.session_state.game_over = True


                elif st.session_state.attempts >= 3:  # Check if attempts limit reached
                    st.image("Game over 2.jpg", width= 500)
                    #st.header("Game Over ")
                    st.caption("Sorry! You've reached the maximum number of attempts.")
                    st.session_state.word = None  # Reset the word
                    st.session_state.game_over = True


                else:
                    st.warning("YOU HAVE 3 CHANCES ONLY")
                    st.subheader("Here is your hint💡", divider="blue")
                    hint = gen_hint(st.session_state.word)
                    st.success(hint)
                    st.write(f"Attempts: {st.session_state.attempts}")




    # Show "Start New Game" Button if Game is Over
    if  st.session_state.guessed_correctly == False:
        if st.button("Start New Game"):
            # Reset all session state variables
            st.session_state.word = None
            st.session_state.guessed_correctly = False
            st.session_state.attempts = 0  # Reset attempts
            st.session_state.game_over = False  # Reset game over state
            st.session_state.previous_category = None  # Reset category state
            st.empty()  # This will clear the layout and force a refresh

        #Stylling the button
        st.markdown("""
        <style>
            .stButton>button {
                font-size: 50px;  # Larger text size
                padding: 40px 60px;  # Bigger button size (top-bottom, left-right)
                background-color: #4CAF50;  # Green background
                color: white;  # White text
                border-radius: 12px;  # Rounded corners
                border: none;  # No border
                cursor: pointer;  # Pointer cursor on hover
                font-weight: bold;  # Bold text
            }
        
            .stButton>button:hover {
                background-color: #45a049;  # Darker green on hover
                transform: scale(1.05);  # Slightly enlarge the button on hover
            }
        </style>
        """, unsafe_allow_html=True)


        #  Log Out button
    if st.button("Log Out"):
         # Clear session state to log out the user
        st.session_state.logged_in = False
        st.session_state.username = None  # Clear the username from session state
        st.session_state.word = None  # Optionally clear any active game data
        st.session_state.attempts = 0
        st.session_state.game_over = False
        st.session_state.previous_category = None
        st.rerun()  # This will reload the app and show the login screen again