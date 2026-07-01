import streamlit as st
import random

# ১. শব্দের তালিকা
word_list = ["python", "developer", "hangman", "creative", "software"]

# স্ট্রিমলিট পেজের ডিজাইন
st.set_page_config(page_title="CodeAlpha Hangman Game", page_icon="🎮")
st.title("🎮 Classic Hangman Game")
st.write("Welcome to the Hangman Game built as part of the CodeAlpha Internship! Guess the letters to find the hidden word.")

# গেমের স্টেট (State) ইনিশিয়ালাইজ করা (যাতে পেজ রিফ্রেশে ডাটা না হারায়)
if "chosen_word" not in st.session_state:
    st.session_state.chosen_word = random.choice(word_list)
    st.session_state.guessed_letters = []
    st.session_state.incorrect_guesses = 0
    st.session_state.max_guesses = 6
    st.session_state.game_over = False

chosen_word = st.session_state.chosen_word
max_guesses = st.session_state.max_guesses

# বর্তমান গেমের অবস্থা স্ক্রিনে দেখানো (_ _ _ এভাবে)
display_word = [letter if letter in st.session_state.guessed_letters else "_" for letter in chosen_word]
st.subheader("Word to guess:")
st.header(" ".join(display_word))

# বাকি থাকা লাইভ বা অ্যাটেম্পট দেখানো
remaining_guesses = max_guesses - st.session_state.incorrect_guesses
st.write(f"❤️ Remaining Attempts: **{remaining_guesses} / {max_guesses}**")
st.write(f"❌ Incorrect Guessed Letters: {', '.join([l for l in st.session_state.guessed_letters if l not in chosen_word])}")

# গেমের লজিক চেক করা
if "_" not in display_word and not st.session_state.game_over:
    st.success(f"🎉 Congratulations! You guessed the word: **{chosen_word}**!")
    st.session_state.game_over = True

elif st.session_state.incorrect_guesses >= max_guesses and not st.session_state.game_over:
    st.error(f"💀 Game Over! You ran out of attempts. The word was: **{chosen_word}**.")
    st.session_state.game_over = True

# ইউজারের কাছ থেকে ইনপুট নেওয়া (যদি গেম শেষ না হয়)
if not st.session_state.game_over:
    # ফর্ম ব্যবহার করা হয়েছে যাতে সাবমিট বাটনে ক্লিক করলে ইনপুট কাজ করে
    with st.form(key="guess_form", clear_on_submit=True):
        guess = st.text_input("Guess a letter:", max_chars=1).lower()
        submit_button = st.form_submit_button(label="Submit Guess")

    if submit_button:
        if not guess.isalpha():
            st.warning("Please enter a valid single letter.")
        elif guess in st.session_state.guessed_letters:
            st.warning(f"You already guessed '{guess}'. Try another one.")
        else:
            st.session_state.guessed_letters.append(guess)
            if guess not in chosen_word:
                st.session_state.incorrect_guesses += 1
            # ইনপুট দেওয়ার পর পেজ রিস্টার্ট করে আপডেট দেখানোর জন্য
            st.rerun()

# নতুন করে গেম শুরু করার বাটন
if st.button("🔄 Restart Game"):
    st.session_state.chosen_word = random.choice(word_list)
    st.session_state.guessed_letters = []
    st.session_state.incorrect_guesses = 0
    st.session_state.game_over = False
    st.rerun()

st.caption("Developed by Mohammad Parvez Hossain | Team 1000")