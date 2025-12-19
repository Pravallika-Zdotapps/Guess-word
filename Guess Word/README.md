# 🎮 Guess the Word Game

An interactive **word-guessing game** where the **computer and player compete** using logical deduction based on **letter match counts**.

The game supports **three different gameplay flows**, all powered by a shared matching engine.

---

## 📌 Features

- 3 Game Modes
- Difficulty-based word lengths
- Fair letter matching logic (order-independent)
- Duplicate letter handling
- Human confirmation for ambiguous matches
- Clean, testable Python design

---

## 🧠 Core Concept

Players guess secret words using **only the number of matching letters** as feedback.

- Letter **position does NOT matter**
- Each letter can be matched **only once**
- Exact match requires **correct order**

---

## 🎯 Difficulty Levels

| Difficulty | Word Length |
|-----------|------------|
| Easy      | 4 letters  |
| Medium    | 5 letters |
| Hard      | 6 letters |

---

## 🔁 Game Flows

### 1️⃣ Computer vs Player  
**(Computer chooses – Player guesses)**

- Computer selects a secret word
- Player guesses repeatedly
- Computer returns match count
- Player wins by guessing the exact word

**Win Condition**


---

### 2️⃣ Player vs Computer  
**(Player chooses – Computer guesses)**

- Player thinks of a secret word
- Computer guesses from the word list
- Player provides match count
- Computer eliminates invalid words logically

If all letters match:
- Player must confirm whether the guess is exact

**Win Condition**


---

### 3️⃣ Dual Guess Mode (Competitive Mode)

- Both player and computer choose secret words
- Each round:
  - Player guesses computer’s word
  - Computer guesses player’s word
- Both receive match feedback

🏆 **Whoever guesses FIRST wins**

---

## ⚠️ Special Rules & Edge Cases

### All Letters Match but Order is Wrong

Example:

- Not a win
- Game continues
- Guess is excluded from future attempts

---

### Inconsistent Feedback Detection

If no valid words remain:

Prevents cheating and infinite loops.

---

## 🛠 Technical Details

### Language
- Python 3

### Word Source
- Text-based word list (e.g., **SOWPODS**)
- Words grouped by length at runtime

---

## 📂 Project Structure


---

## 🔧 Core Functions

| Function | Description |
|-------|------------|
| `choose_difficulty()` | Select difficulty |
| `pick_secret_word()` | Random word selection |
| `get_valid_guess()` | Input validation |
| `count_letter_matches()` | Letter matching logic |
| `confirm_exact_match()` | Resolve full-match ambiguity |
| `computer_vs_player()` | Mode 1 |
| `player_vs_computer()` | Mode 2 |
| `dual_guess_game()` | Mode 3 |

---

## 🧪 Testing

- Unit tests using **pytest**
- Covers:
  - Matching logic
  - Duplicate letters
  - Word filtering
  - Empty possibilities
- Manual testing for interactive flows

Run tests:
```bash
pytest
