import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent

SCRIPTS = [
    "week1/pipeline_skeleton.py",
    "week2/calibration_demo.py",
    "week3/uncertainty_demo.py",
    "week4/safety_demo.py",
    "week5/grpo_demo.py",
    "week6/planning_demo.py",
    "week6/coordination_demo.py",
    "week7/integration_demo.py",
    "week8/capstone_demo.py",
]

def main():
    for script in SCRIPTS:
        print(f"\n=== Running {script} ===")
        subprocess.run([sys.executable, str(ROOT / script)], check=True, cwd=str(ROOT))
    print("\nAll demos completed. See results/ for generated plots and JSON metrics.")

if __name__ == "__main__":
    main()
