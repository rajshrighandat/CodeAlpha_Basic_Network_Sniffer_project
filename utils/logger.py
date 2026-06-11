"""
Logging Utility Module
Handles logging of packet capture activities
"""

import logging
from datetime import datetime

def setup_logger():
    """
    Configure and return logger instance
    Returns:
        logging.Logger: Configured logger
    """
    logger = logging.getLogger('NetworkSniffer')
    logger.setLevel(logging.INFO)
    
    # File handler
    log_filename = f"sniffer_log_{datetime.now().strftime('%Y%m%d_%H%M%S')}.log"
    file_handler = logging.FileHandler(log_filename)
    file_handler.setLevel(logging.INFO)
    
    # Formatter
    formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')
    file_handler.setFormatter(formatter)
    
    logger.addHandler(file_handler)
    
    return logger