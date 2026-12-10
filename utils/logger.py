import pathlib
from datetime import datetime
import logging

logs_dir = pathlib.Path("logs")
logs_dir.mkdir(exist_ok=True)

timestamp = datetime.now().strftime("%d-%m-%Y_%H-%M-%S")

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(name)s - %(message)s", 
    force=True,
    handlers=[
        logging.FileHandler(logs_dir / f"log_{timestamp}.log", encoding="utf-8"), 
        logging.StreamHandler()                                                   
    ]
)


logger = logging.getLogger(__name__)