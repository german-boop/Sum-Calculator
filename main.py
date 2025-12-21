#!/usr/bin/env python3
"""
Sum Calculator (1 to n)

A colorful Python terminal application to calculate the sum of numbers
from 1 to n, with input validation and clean code practices.

Features:
- Validates user input (handles invalid inputs gracefully)
- Accepts decimal numbers (rounds to nearest integer)
- Colorful terminal output using colorama
- PEP 8 compliant code
- Professional error handling
"""

import sys
from colorama import init, Fore, Style

# Initialize colorama for Windows compatibility
init(autoreset=True)


def print_banner():
    """Display the application banner."""
    print(Fore.CYAN + "=" * 60)
    print(Fore.YELLOW + r"""
  _____ _   _ _   _ __  __    _    _   _ ____  
 / ____| \ | | | | |  \/  |  / \  | \ | / ___| 
| (___ |  \| | | | | |\/| | / _ \ |  \| \___ \ 
 \___ \| |\  | | | | |  | |/ ___ \| |\  |___) |
 ____) |_| \_|\___/|_|  |_/_/   \_\_| \_|____/ 
    """)
    print(Fore.CYAN + "=" * 60)
    print(Fore.GREEN + "Welcome to the Sum Calculator!")
    print(Fore.WHITE + "Calculates the sum of numbers from 1 to n\n")


def get_user_input():
    """
    Get and validate user input.
    
    Returns:
        int: Validated integer input from user
    """
    while True:
        try:
            # Get input with colorful prompt
            print(Fore.YELLOW + "─" * 40)
            user_input = input(Fore.CYAN + "Enter a number (n): " + Fore.WHITE)
            
            # Try to convert to float first (to handle decimals)
            number = float(user_input)
            
            # Check for empty input
            if user_input.strip() == "":
                print(Fore.RED + "❌ Error: Input cannot be empty!")
                continue
            
            # Round to nearest integer
            n = round(number)
            
            # Validate that n is positive
            if n <= 0:
                print(Fore.RED + "❌ Error: Please enter a positive number!")
                continue
            
            # Confirm decimal rounding if applicable
            if number != n:
                print(Fore.MAGENTA + f"⚠ Note: Rounded {number} to {n}")
            
            return n
            
        except ValueError:
            print(Fore.RED + "❌ Error: Please enter a valid number!")
        except KeyboardInterrupt:
            print(Fore.YELLOW + "\n👋 Goodbye!")
            sys.exit(0)


def calculate_sum(n):
    """
    Calculate the sum of numbers from 1 to n.
    
    Args:
        n (int): The upper limit
    
    Returns:
        int: The sum from 1 to n
    """
    # Using the mathematical formula: sum = n * (n + 1) / 2
    # This is more efficient than looping for large n
    return n * (n + 1) // 2


def display_result(n, total):
    """
    Display the calculation result in a formatted way.
    
    Args:
        n (int): The upper limit
        total (int): The calculated sum
    """
    print(Fore.GREEN + "\n" + "✨" * 40)
    print(Fore.YELLOW + "📊 CALCULATION RESULT")
    print(Fore.GREEN + "─" * 40)
    
    # Show the calculation
    print(Fore.CYAN + "Formula used:")
    print(Fore.WHITE + f"  Sum = 1 + 2 + 3 + ... + {n}")
    
    # Show the mathematical formula
    print(Fore.CYAN + "\nMathematical formula:")
    print(Fore.WHITE + f"  Sum = n × (n + 1) ÷ 2")
    print(Fore.WHITE + f"      = {n} × ({n} + 1) ÷ 2")
    
    # Show the result
    print(Fore.CYAN + "\n🎯 Result:")
    print(Fore.GREEN + f"  The sum of numbers from 1 to {n} is: " + 
          Fore.YELLOW + Style.BRIGHT + f"{total:,}")
    
    # Optional: Show sequential addition for small n
    if n <= 10:
        print(Fore.CYAN + "\n🔢 Step by step:")
        numbers = " + ".join(str(i) for i in range(1, n + 1))
        print(Fore.WHITE + f"  {numbers} = {total}")
    
    print(Fore.GREEN + "✨" * 40 + "\n")


def display_proof(n, total):
    """
    Display mathematical proof/verification.
    
    Args:
        n (int): The upper limit
        total (int): The calculated sum
    """
    print(Fore.MAGENTA + "🧮 Mathematical Proof:")
    print(Fore.WHITE + f"  For n = {n}:")
    print(Fore.WHITE + f"  S = 1 + 2 + 3 + ... + {n}")
    print(Fore.WHITE + f"  S = {n} + ... + 3 + 2 + 1  (reversed)")
    print(Fore.WHITE + "  ─────────────────────────")
    print(Fore.WHITE + f"  2S = ({n}+1) + ({n}+1) + ... ({n}+1)  ({n} times)")
    print(Fore.WHITE + f"  2S = {n} × ({n} + 1)")
    print(Fore.WHITE + f"  S = {n} × ({n} + 1) ÷ 2 = {total}\n")


def ask_to_continue():
    """
    Ask user if they want to continue or exit.
    
    Returns:
        bool: True if user wants to continue, False otherwise
    """
    while True:
        try:
            choice = input(Fore.CYAN + "🔄 Calculate another sum? (y/n): " + Fore.WHITE).lower().strip()
            
            if choice in ['y', 'yes', '']:
                print("\n" + Fore.BLUE + "=" * 60)
                return True
            elif choice in ['n', 'no']:
                return False
            else:
                print(Fore.RED + "❌ Please enter 'y' or 'n'")
                
        except KeyboardInterrupt:
            return False


def main():
    """Main function to run the sum calculator."""
    print_banner()
    
    while True:
        try:
            # Get valid input from user
            n = get_user_input()
            
            # Calculate the sum
            total = calculate_sum(n)
            
            # Display results
            display_result(n, total)
            
            # Optional: Show mathematical proof for n <= 20
            if n <= 20:
                display_proof(n, total)
            
            # Ask to continue
            if not ask_to_continue():
                break
                
        except Exception as e:
            print(Fore.RED + f"❌ Unexpected error: {e}")
            print(Fore.YELLOW + "Please try again.\n")
    
    # Exit message
    print(Fore.GREEN + "\n" + "=" * 60)
    print(Fore.YELLOW + "🎉 Thank you for using the Sum Calculator!")
    print(Fore.CYAN + "👨‍💻 Created by: [Your Name]")
    print(Fore.CYAN + "📧 Contact: [your.email@example.com]")
    print(Fore.GREEN + "=" * 60)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print(Fore.YELLOW + "\n\n👋 Program interrupted. Goodbye!")
        sys.exit(0)
    except Exception as e:
        print(Fore.RED + f"\n💥 Critical error: {e}")
        sys.exit(1)
