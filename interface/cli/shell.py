import sys
import os

# Add project root to path
sys.path.append("/home/cerberusmrxi/Desktop/Cerberus Penthouse")

from core.cerebrum.main import CerebrumCore

def main():
    print("""
    ========================================
     CERBERUS PENTHOUSE AI OPERATING SYSTEM
    ========================================
    Version: 1.0.0-Sigma
    Author: Sudeepa Wanigarathna
    Status: SYSTEM ACTIVE
    """)
    
    cerebrum = CerebrumCore()
    
    while True:
        try:
            cmd = input("\ncerberus > ").strip()
            if not cmd: continue
            if cmd in ["exit", "quit", "shutdown"]:
                print("[SYS] Shutting down Cerberus Penthouse...")
                break
                
            result = cerebrum.execute_nl_command(cmd)
            print(f"\n[AI RESPONSE]\n{json.dumps(result, indent=2)}")
            
        except KeyboardInterrupt:
            print("\n[SYS] Shutdown signal received.")
            break
        except Exception as e:
            print(f"[ERROR] System failure: {e}")

if __name__ == "__main__":
    import json
    main()
