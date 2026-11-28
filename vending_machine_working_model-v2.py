"""
Theory of Computation (TOC) Working Model
Project: Design and Implementation of a Vending Machine Using Finite State Automata (Mealy Machine)
Institution: Uttaranchal Institute of Technology (UIT)
Submitted To: Mr. Ankit Chamoli
"""

import time


class VendingMachineMealy:
    def __init__(self):
        # Formal 6-Tuple Definition: M = (Q, Sigma, Delta, delta, lambda, q0)
        self.states = {"q0": 0, "q5": 5, "q10": 10}
        self.input_alphabet = ["5", "10", "C"]
        self.current_state = "q0"
        self.item_price = 15
        self.item_name = "Cold Drink / Snack Pack"

        # Transition function delta: (current_state, input) -> next_state
        self.delta = {
            ("q0", "5"): "q5",
            ("q0", "10"): "q10",
            ("q0", "C"): "q0",
            ("q5", "5"): "q10",
            ("q5", "10"): "q0",
            ("q5", "C"): "q0",
            ("q10", "5"): "q0",
            ("q10", "10"): "q0",
            ("q10", "C"): "q0",
        }

        # Output function lambda: (current_state, input) -> output_action
        self.lambda_out = {
            ("q0", "5"): "O0: Balance Rs. 5 (Need Rs. 10 more)",
            ("q0", "10"): "O0: Balance Rs. 10 (Need Rs. 5 more)",
            ("q0", "C"): "O0: Nothing to refund",
            ("q5", "5"): "O0: Balance Rs. 10 (Need Rs. 5 more)",
            ("q5", "10"): "O1: DISPENSE ITEM! (Exact Rs. 15 paid)",
            ("q5", "C"): "O3: REFUND Rs. 5 (Transaction Cancelled)",
            ("q10", "5"): "O1: DISPENSE ITEM! (Exact Rs. 15 paid)",
            ("q10", "10"): "O2: DISPENSE ITEM + RETURN Rs. 5 CHANGE!",
            ("q10", "C"): "O4: REFUND Rs. 10 (Transaction Cancelled)",
        }

    def display_banner(self):
        print("=" * 66)
        print("   THEORY OF COMPUTATION - MEALY MACHINE VENDING SIMULATOR")
        print("   Uttaranchal Institute of Technology | Prof. Ankit Chamoli")
        print("=" * 66)
        print(f"Product: {self.item_name} | Cost: Rs. {self.item_price}")
        print("States (Q)          : {q0 (Rs.0), q5 (Rs.5), q10 (Rs.10)}")
        print("Input Alphabet (E)  : {5 (Rs.5), 10 (Rs.10), C (Cancel)}")
        print("-" * 66)

    def process_input(self, user_input):
        if user_input not in self.input_alphabet:
            print(f"[ERROR] Invalid Symbol '{user_input}' not in Alphabet {{5, 10, C}}!")
            return

        prev_state = self.current_state
        next_state = self.delta[(prev_state, user_input)]
        output_signal = self.lambda_out[(prev_state, user_input)]

        print(f"  -> Input Read (sigma)       : {user_input}")
        print(f"  -> Transition delta({prev_state}, {user_input}) : {prev_state} ---> {next_state}")
        print(f"  -> Output lambda({prev_state}, {user_input})    : {output_signal}")

        self.current_state = next_state
        print(f"  -> Current Active State     : {self.current_state} (Stored Credit: Rs. {self.states[self.current_state]})")
        print("-" * 66)

    def run_interactive(self):
        self.display_banner()
        print(f"Initial State: {self.current_state} (Balance: Rs. 0)")
        print("Commands: '5' = Insert Rs.5 | '10' = Insert Rs.10 | 'C' = Cancel | 'Q' = Quit")
        print("-" * 66)

        while True:
            try:
                choice = input(f"[{self.current_state} | Rs.{self.states[self.current_state]}] Enter Input (5 / 10 / C / Q): ").strip().upper()
            except (EOFError, KeyboardInterrupt):
                print("\nExiting simulation. Thank you!")
                break

            if choice == "Q":
                print("Simulation terminated. Goodbye!")
                break

            self.process_input(choice)


if __name__ == "__main__":
    vm = VendingMachineMealy()
    vm.run_interactive()
