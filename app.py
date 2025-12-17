#!/usr/bin/env python3
"""
LSAT Practice Quiz Application
An interactive quiz app for practicing LSAT-style questions
"""

import random
from typing import List, Dict


class Question:
    """Represents a single LSAT practice question"""
    
    def __init__(self, question: str, options: List[str], correct_answer: int, explanation: str, category: str):
        self.question = question
        self.options = options
        self.correct_answer = correct_answer
        self.explanation = explanation
        self.category = category


class LSATQuiz:
    """Main quiz application class"""
    
    def __init__(self):
        self.questions = self._load_questions()
        self.score = 0
        self.total_questions = 0
        
    def _load_questions(self) -> List[Question]:
        """Load sample LSAT-style questions"""
        return [
            Question(
                "All lawyers are professionals. Some professionals are wealthy. "
                "Which of the following conclusions can be validly drawn?",
                [
                    "A) All lawyers are wealthy",
                    "B) Some lawyers are wealthy",
                    "C) No lawyers are wealthy",
                    "D) Some wealthy people are lawyers",
                    "E) None of the above can be validly concluded"
                ],
                4,
                "The correct answer is E. While we know all lawyers are professionals "
                "and some professionals are wealthy, we cannot determine if any lawyers "
                "are among the wealthy professionals. The premises don't establish a "
                "definite connection between lawyers and wealth.",
                "Logical Reasoning"
            ),
            Question(
                "If the museum is open, then the cafe is open. The cafe is closed. "
                "What can we conclude?",
                [
                    "A) The museum is open",
                    "B) The museum is closed",
                    "C) The museum may or may not be open",
                    "D) The cafe will open later",
                    "E) Nothing can be concluded"
                ],
                1,
                "The correct answer is B. This is modus tollens reasoning. If P then Q, "
                "not Q, therefore not P. Since the cafe is closed (not Q) and we know "
                "if the museum is open then the cafe is open (if P then Q), we can "
                "conclude the museum must be closed (not P).",
                "Logical Reasoning"
            ),
            Question(
                "A study found that people who drink coffee daily have a lower risk of "
                "heart disease. Which of the following weakens this argument the most?",
                [
                    "A) Coffee contains antioxidants",
                    "B) People who drink coffee also tend to exercise more regularly",
                    "C) Some people don't like the taste of coffee",
                    "D) Coffee consumption has increased over the past decade",
                    "E) Heart disease is influenced by genetic factors"
                ],
                1,
                "The correct answer is B. This presents an alternative explanation for "
                "the correlation. If coffee drinkers also exercise more, the lower heart "
                "disease risk could be due to exercise rather than coffee consumption. "
                "This weakens the causal relationship suggested by the argument.",
                "Logical Reasoning"
            ),
            Question(
                "Either the defendant was at the scene of the crime or the witness is "
                "lying. The defendant was not at the scene. Therefore:",
                [
                    "A) The witness is telling the truth",
                    "B) The witness is lying",
                    "C) The defendant is innocent",
                    "D) More evidence is needed",
                    "E) The witness may have been mistaken"
                ],
                1,
                "The correct answer is B. This is disjunctive syllogism. We have 'Either "
                "A or B' and 'not A', which allows us to conclude 'B'. Since the defendant "
                "was not at the scene, and it's either one or the other, the witness must "
                "be lying.",
                "Logical Reasoning"
            ),
            Question(
                "Every student in the advanced class passed the exam. Maria is in the "
                "advanced class. Which conclusion follows?",
                [
                    "A) Maria studied hard",
                    "B) Maria passed the exam",
                    "C) Maria is a good student",
                    "D) The exam was easy",
                    "E) Maria helped other students"
                ],
                1,
                "The correct answer is B. This is a straightforward deductive argument. "
                "If every student in the advanced class passed (universal statement) and "
                "Maria is in the advanced class (particular instance), then Maria must "
                "have passed the exam.",
                "Logical Reasoning"
            )
        ]
    
    def display_welcome(self):
        """Display welcome message"""
        print("="*60)
        print("Welcome to the LSAT Practice Quiz!")
        print("="*60)
        print("\nThis quiz contains sample LSAT-style logical reasoning questions.")
        print("Answer each question by entering the letter of your choice (A-E).")
        print("You'll receive immediate feedback with explanations.\n")
        print("="*60)
    
    def ask_question(self, question: Question) -> bool:
        """Present a question and get user's answer"""
        print(f"\n[{question.category}]")
        print(f"\n{question.question}\n")
        
        for option in question.options:
            print(option)
        
        while True:
            answer = input("\nYour answer (A-E): ").strip().upper()
            if answer in ['A', 'B', 'C', 'D', 'E']:
                break
            print("Invalid input. Please enter A, B, C, D, or E.")
        
        answer_index = ord(answer) - ord('A')
        is_correct = answer_index == question.correct_answer
        
        print("\n" + "-"*60)
        if is_correct:
            print("✓ CORRECT!")
            self.score += 1
        else:
            correct_letter = chr(ord('A') + question.correct_answer)
            print(f"✗ INCORRECT. The correct answer is {correct_letter}.")
        
        print(f"\nExplanation: {question.explanation}")
        print("-"*60)
        
        return is_correct
    
    def run_quiz(self, num_questions: int = None):
        """Run the quiz"""
        self.display_welcome()
        
        questions = self.questions.copy()
        random.shuffle(questions)
        
        if num_questions:
            questions = questions[:num_questions]
        
        for i, question in enumerate(questions, 1):
            print(f"\n\nQuestion {i} of {len(questions)}")
            self.ask_question(question)
            self.total_questions += 1
            
            if i < len(questions):
                input("\nPress Enter to continue to the next question...")
        
        self.display_results()
    
    def display_results(self):
        """Display final quiz results"""
        print("\n\n" + "="*60)
        print("QUIZ COMPLETE!")
        print("="*60)
        print(f"\nYour Score: {self.score} out of {self.total_questions}")
        
        percentage = (self.score / self.total_questions * 100) if self.total_questions > 0 else 0
        print(f"Percentage: {percentage:.1f}%")
        
        if percentage >= 80:
            print("\n🌟 Excellent work! You're showing strong LSAT reasoning skills!")
        elif percentage >= 60:
            print("\n👍 Good job! Keep practicing to improve your score.")
        else:
            print("\n📚 Keep studying! Review the explanations and try again.")
        
        print("\n" + "="*60)


def main():
    """Main entry point"""
    quiz = LSATQuiz()
    
    print("\nHow many questions would you like to answer?")
    print(f"Available questions: {len(quiz.questions)}")
    
    while True:
        try:
            choice = input("Enter number (or press Enter for all questions): ").strip()
            if choice == "":
                num_questions = None
                break
            num_questions = int(choice)
            if 1 <= num_questions <= len(quiz.questions):
                break
            print(f"Please enter a number between 1 and {len(quiz.questions)}")
        except ValueError:
            print("Invalid input. Please enter a number.")
    
    quiz.run_quiz(num_questions)
    
    # Ask if user wants to try again
    while True:
        again = input("\nWould you like to take the quiz again? (y/n): ").strip().lower()
        if again in ['y', 'yes']:
            quiz = LSATQuiz()
            quiz.run_quiz(num_questions)
        elif again in ['n', 'no']:
            print("\nThank you for practicing! Good luck with your LSAT preparation!")
            break
        else:
            print("Please enter 'y' or 'n'")


if __name__ == "__main__":
    main()
