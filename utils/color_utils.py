"""
Color Utilities Module
Provides colored terminal output for better readability
"""

from colorama import init, Fore, Style

# Initialize colorama for cross-platform support
init(autoreset=True)

class ColorFormatter:
    """Handles colored output formatting"""
    
    @staticmethod
    def success(text):
        """Success message - Green"""
        return f"{Fore.GREEN}{text}{Style.RESET_ALL}"
    
    @staticmethod
    def error(text):
        """Error message - Red"""
        return f"{Fore.RED}{text}{Style.RESET_ALL}"
    
    @staticmethod
    def warning(text):
        """Warning message - Yellow"""
        return f"{Fore.YELLOW}{text}{Style.RESET_ALL}"
    
    @staticmethod
    def info(text):
        """Info message - Cyan"""
        return f"{Fore.CYAN}{text}{Style.RESET_ALL}"
    
    @staticmethod
    def header(text):
        """Header message - Magenta + Bold"""
        return f"{Fore.MAGENTA}{Style.BRIGHT}{text}{Style.RESET_ALL}"
    
    @staticmethod
    def debug(text):
        """Debug message - Blue"""
        return f"{Fore.BLUE}{text}{Style.RESET_ALL}"