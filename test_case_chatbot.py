import json
import os

class TestCaseChatbot:
    def __init__(self):
        self.load_test_cases()
        self.current_test_case = None
        self.history = []
        
    def load_test_cases(self):
        """Load test cases from JSON file"""
        with open("generated_test_cases.json", "r") as f:
            self.data = json.load(f)
        self.test_cases = self.data["test_cases"]
    
    def clear_screen(self):
        """Clear terminal screen"""
        os.system('cls' if os.name == 'nt' else 'clear')
    
    def print_header(self):
        """Print chatbot header"""
        print("=" * 80)
        print("TEST CASE INTERACTIVE CHATBOT".center(80))
        print("=" * 80)
        print()
    
    def show_main_menu(self):
        """Display main menu"""
        self.clear_screen()
        self.print_header()
        
        print("Welcome to Test Case Explorer!")
        print("-" * 80)
        print(f"Feature: {self.data['feature']}")
        print(f"Actor: {self.data['actor']}")
        print(f"Total Test Cases: {len(self.test_cases)}")
        print()
        print("OPTIONS:")
        print("1. Browse all test cases")
        print("2. View test case by ID")
        print("3. Filter by test type (Positive/Negative/Edge)")
        print("4. View test case summary")
        print("5. Exit")
        print()
    
    def show_test_case_list(self):
        """Display all test cases in a list format"""
        self.clear_screen()
        self.print_header()
        
        print("ALL TEST CASES")
        print("-" * 80)
        print(f"{'ID':<12} {'Title':<45} {'Type':<10}")
        print("-" * 80)
        
        for i, tc in enumerate(self.test_cases, 1):
            test_id = tc["test_case_id"]
            title = tc["test_case_title"][:42] + "..." if len(tc["test_case_title"]) > 42 else tc["test_case_title"]
            test_type = tc["test_type"]
            print(f"{test_id:<12} {title:<45} {test_type:<10}")
        
        print("-" * 80)
        print("Enter test case ID to view details (e.g., TC_PWD_001) or press Enter to go back:")
        test_id = input(">> ").strip().upper()
        
        if test_id:
            self.show_test_case_details(test_id)
        else:
            return
    
    def show_test_case_details(self, test_id):
        """Display detailed information about a specific test case"""
        tc = None
        for test_case in self.test_cases:
            if test_case["test_case_id"] == test_id:
                tc = test_case
                break
        
        if not tc:
            print(f"\n[ERROR] Test case '{test_id}' not found!")
            input("Press Enter to continue...")
            return
        
        self.clear_screen()
        self.print_header()
        
        print(f"TEST CASE: {tc['test_case_id']}")
        print("=" * 80)
        
        print(f"\nTitle: {tc['test_case_title']}")
        print(f"Type: {tc['test_type']}")
        
        print(f"\nPRECONDITIONS:")
        print("-" * 80)
        for i, precond in enumerate(tc['preconditions'], 1):
            print(f"  {i}. {precond}")
        
        print(f"\nTEST STEPS:")
        print("-" * 80)
        for step in tc['test_steps']:
            print(f"  {step}")
        
        print(f"\nTEST DATA:")
        print("-" * 80)
        for key, value in tc['test_data'].items():
            print(f"  • {key}: {value}")
        
        print(f"\nEXPECTED RESULT:")
        print("-" * 80)
        print(f"  {tc['expected_result']}")
        
        print("\n" + "=" * 80)
        print("OPTIONS: (N)ext, (P)revious, (L)ist all, (M)ain menu, (E)xit")
        choice = input(">> ").strip().lower()
        
        if choice == 'n':
            current_idx = next((i for i, tc in enumerate(self.test_cases) if tc['test_case_id'] == test_id), 0)
            if current_idx < len(self.test_cases) - 1:
                next_id = self.test_cases[current_idx + 1]['test_case_id']
                self.show_test_case_details(next_id)
            else:
                print("[INFO] You are at the last test case!")
                input("Press Enter to continue...")
                self.show_test_case_details(test_id)
        elif choice == 'p':
            current_idx = next((i for i, tc in enumerate(self.test_cases) if tc['test_case_id'] == test_id), 0)
            if current_idx > 0:
                prev_id = self.test_cases[current_idx - 1]['test_case_id']
                self.show_test_case_details(prev_id)
            else:
                print("[INFO] You are at the first test case!")
                input("Press Enter to continue...")
                self.show_test_case_details(test_id)
        elif choice == 'l':
            self.show_test_case_list()
        elif choice == 'm':
            return
        elif choice == 'e':
            print("\nThank you for using Test Case Chatbot!")
            exit()
        else:
            print("[ERROR] Invalid choice!")
            input("Press Enter to continue...")
            self.show_test_case_details(test_id)
    
    def filter_by_type(self):
        """Filter test cases by type"""
        self.clear_screen()
        self.print_header()
        
        print("FILTER BY TEST TYPE")
        print("-" * 80)
        print("1. Positive")
        print("2. Negative")
        print("3. Edge")
        print()
        
        choice = input("Select test type (1-3) or press Enter to go back: >> ").strip()
        
        type_map = {"1": "Positive", "2": "Negative", "3": "Edge"}
        if choice not in type_map:
            return
        
        selected_type = type_map[choice]
        filtered = [tc for tc in self.test_cases if tc['test_type'] == selected_type]
        
        self.clear_screen()
        self.print_header()
        
        print(f"TEST CASES - {selected_type.upper()} SCENARIOS")
        print(f"Total: {len(filtered)}")
        print("-" * 80)
        print(f"{'ID':<12} {'Title':<45} {'Type':<10}")
        print("-" * 80)
        
        for tc in filtered:
            test_id = tc["test_case_id"]
            title = tc["test_case_title"][:42] + "..." if len(tc["test_case_title"]) > 42 else tc["test_case_title"]
            test_type = tc["test_type"]
            print(f"{test_id:<12} {title:<45} {test_type:<10}")
        
        print("-" * 80)
        print("Enter test case ID to view details or press Enter to go back:")
        test_id = input(">> ").strip().upper()
        
        if test_id:
            self.show_test_case_details(test_id)
    
    def show_summary(self):
        """Display test case summary statistics"""
        self.clear_screen()
        self.print_header()
        
        print("TEST CASE SUMMARY")
        print("=" * 80)
        print(f"Feature: {self.data['feature']}")
        print(f"Actor: {self.data['actor']}")
        print("=" * 80)
        
        positive = [tc for tc in self.test_cases if tc['test_type'] == 'Positive']
        negative = [tc for tc in self.test_cases if tc['test_type'] == 'Negative']
        edge = [tc for tc in self.test_cases if tc['test_type'] == 'Edge']
        
        print(f"\nTEST CASE BREAKDOWN:")
        print(f"  Positive Scenarios:  {len(positive)} ({len(positive)*100//len(self.test_cases)}%)")
        print(f"  Negative Scenarios:  {len(negative)} ({len(negative)*100//len(self.test_cases)}%)")
        print(f"  Edge Cases:          {len(edge)} ({len(edge)*100//len(self.test_cases)}%)")
        print(f"  Total:               {len(self.test_cases)}")
        
        print(f"\nPOSITIVE TEST CASES:")
        for tc in positive:
            print(f"  • {tc['test_case_id']}: {tc['test_case_title']}")
        
        print(f"\nNEGATIVE TEST CASES:")
        for tc in negative:
            print(f"  • {tc['test_case_id']}: {tc['test_case_title']}")
        
        print(f"\nEDGE CASES:")
        for tc in edge:
            print(f"  • {tc['test_case_id']}: {tc['test_case_title']}")
        
        print("\n" + "=" * 80)
        input("Press Enter to go back to main menu...")
    
    def run(self):
        """Main chatbot loop"""
        while True:
            self.show_main_menu()
            choice = input("Enter your choice (1-5): >> ").strip()
            
            if choice == "1":
                self.show_test_case_list()
            elif choice == "2":
                self.clear_screen()
                self.print_header()
                print("VIEW TEST CASE BY ID")
                print("-" * 80)
                test_id = input("Enter test case ID (e.g., TC_PWD_001): >> ").strip().upper()
                self.show_test_case_details(test_id)
            elif choice == "3":
                self.filter_by_type()
            elif choice == "4":
                self.show_summary()
            elif choice == "5":
                self.clear_screen()
                print("\n" + "=" * 80)
                print("Thank you for using Test Case Interactive Chatbot!".center(80))
                print("=" * 80)
                break
            else:
                print("[ERROR] Invalid choice! Please enter 1-5")
                input("Press Enter to continue...")

if __name__ == "__main__":
    chatbot = TestCaseChatbot()
    chatbot.run()
