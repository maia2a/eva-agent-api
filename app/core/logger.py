import json
import logging
import os
from datetime import datetime

LOG_FILE = "logs/eva_agent.log"
os.makedirs("logs", exist_ok=True)

class JSONFormatter(logging.Formatter):
    def format(self, record: logging.LogRecord) -> str:
        log_record = {
            "timestamp": datetime.utcnow().isoformat(),
            "level": record.levelname,
            "message": record.getMessage()
        }
        
        # Se 'extra_data' não existir, ele retorna None e o Pylance não reclama
        extra_data = getattr(record, "extra_data", None)
        if isinstance(extra_data, dict):
            log_record.update(extra_data)
            
        return json.dumps(log_record)

logger = logging.getLogger("CloudWatchMock")
logger.setLevel(logging.INFO)

file_handler = logging.FileHandler(LOG_FILE)
file_handler.setFormatter(JSONFormatter())

# Evita duplicar logs se rodar múltiplas vezes no mesmo processo
if not logger.handlers:
    logger.addHandler(file_handler)