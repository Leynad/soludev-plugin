import logging
import sys
from pathlib import Path
from datetime import datetime
import time

from src.config import Config
from src.soludev_client import SoluDevClient
from src.anecdotes_client import AnecdotesClient
from src.evidence_formatter import EvidenceFormatter

def setup_logging():
    log_file = Path(Config.LOG_FILE)
    log_file.parent.mkdir(parents=True, exist_ok=True)
    logging.basicConfig(
        level=getattr(logging, Config.LOG_LEVEL),
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler(log_file),
            logging.StreamHandler(sys.stdout)
        ]
    )

logger = logging.getLogger(__name__)

class SoluDevPlugin:
    def __init__(self):
        self.soludev_client = SoluDevClient(Config.SOLUDEV_BASE_URL, Config.SOLUDEV_USERNAME, Config.SOLUDEV_API_KEY)
        self.anecdotes_client = AnecdotesClient(Config.ANECDOTES_API_TOKEN)
    
    def run(self) -> bool:
        logger.info("=" * 60)
        logger.info("Starting SoluDev Plugin Execution")
        logger.info(f"Timestamp: {datetime.now().isoformat()}")
        logger.info("=" * 60)
        
        try:
            logger.info("Step 1: Testing connections...")
            if not self._test_connections():
                logger.error("Connection tests failed")
                return False
            
            logger.info("Step 2: Collecting data from SoluDev...")
            users = self.soludev_client.get_users()
            roles = self.soludev_client.get_roles()
            
            if users is None or roles is None:
                logger.error("Failed to collect data from SoluDev")
                return False
            
            if len(users) == 0 or len(roles) == 0:
                logger.warning("Warning: No users or roles collected")
            
            logger.info(f"Collected: {len(users)} users, {len(roles)} roles")
            
            logger.info("Step 3: Formatting evidence...")
            users_evidence = EvidenceFormatter.format_users_evidence(users)
            roles_evidence = EvidenceFormatter.format_roles_evidence(roles)
            
            logger.info("Step 4: Pushing evidence to Anecdotes...")
            users_evidence_id = self.anecdotes_client.push_evidence(users_evidence, evidence_type='users_and_roles')
            
            if users_evidence_id is None:
                logger.error("Failed to push users evidence")
                return False
            
            roles_evidence_id = self.anecdotes_client.push_evidence(roles_evidence, evidence_type='roles_and_permissions')
            
            if roles_evidence_id is None:
                logger.error("Failed to push roles evidence")
                return False
            
            logger.info("=" * 60)
            logger.info("✓ Plugin execution completed successfully")
            logger.info(f"Users Evidence ID: {users_evidence_id}")
            logger.info(f"Roles Evidence ID: {roles_evidence_id}")
            logger.info("=" * 60)
            return True
        except Exception as e:
            logger.error(f"Unexpected error during execution: {str(e)}", exc_info=True)
            return False
    
    def _test_connections(self) -> bool:
        soludev_ok = self.soludev_client.authenticate()
        anecdotes_ok = self.anecdotes_client.test_connection()
        
        if soludev_ok:
            logger.info("✓ SoluDev connection OK")
        else:
            logger.error("✗ SoluDev connection failed")
        
        if anecdotes_ok:
            logger.info("✓ Anecdotes connection OK")
        else:
            logger.error("✗ Anecdotes connection failed")
        
        return soludev_ok and anecdotes_ok

def main():
    setup_logging()
    try:
        Config.validate()
        logger.info("Configuration validated successfully")
    except ValueError as e:
        logger.error(f"Configuration error: {str(e)}")
        sys.exit(1)
    
    plugin = SoluDevPlugin()
    
    # Run in a loop with retry logic
    while True:
        success = plugin.run()
        
        if success:
            logger.info("✓ Run successful! Waiting 300 seconds before next execution...")
            time.sleep(300)
        else:
            logger.warning("⚠ Run failed. Waiting 60 seconds before retry...")
            time.sleep(60)

if __name__ == "__main__":
    main()
