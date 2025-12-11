import logging
import json
from flask import has_request_context, request

class JSONLogFormatter(logging.Formatter):
    def format(self, record):
        log_entry = {
            "timestamp": self.formatTime(record, self.datefmt),
            "level": record.levelname,
            "message": record.getMessage(),
            "module": record.module,
        }
        
        if has_request_context():
            log_entry["method"] = request.method
            log_entry["path"] = request.path
            log_entry["remote_addr"] = request.remote_addr
            
        return json.dumps(log_entry)

def setup_logging(app):
    handler = logging.StreamHandler()
    handler.setFormatter(JSONLogFormatter())
    app.logger.addHandler(handler)
    app.logger.setLevel(logging.INFO)
    # Remove default Flask handlers to avoid duplicate/non-json logs
    app.logger.removeHandler(default_handler)

from flask.logging import default_handler
