from pathlib import Path
import sys
ROOT = Path(__file__).resolve().parents[1]
sys.path.append(str(ROOT))
from models.htd_irl import HTDPlanner

def main():
    planner = HTDPlanner()
    print("Full plan:")
    for node in planner.plan():
        print(" -", node)
    print("\nReplan from navigate_to_resident:")
    for node in planner.replan_branch("navigate_to_resident"):
        print(" -", node)

if __name__ == "__main__":
    main()
