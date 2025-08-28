import logging

# Configure logging system
logging.basicConfig(
    filename="app.log",               
    level=logging.ERROR,               
    format="%(asctime)s - %(levelname)s - %(message)s"  
)


def divide(a, b):
    try:
        return a / b
    except Exception as e:
        logging.error("Error occurred while dividing %s by %s: %s", a, b, e)
        return None


print(divide(10, 2))   
print(divide(5, 0))    