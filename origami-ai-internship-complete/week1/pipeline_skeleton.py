from pathlib import Path
import sys
ROOT = Path(__file__).resolve().parents[1]
sys.path.append(str(ROOT))
from models.pic2_pipeline import PIC2Pipeline

def main():
    pipeline = PIC2Pipeline()
    obs = {"position": (0, 0), "goal": (9, 9), "sensor": 0.1, "sensor_reference": 0.0, "sensor_age": 0}
    output = pipeline.step(obs)
    print("Action:", output.action)
    print("Metadata:", output.metadata)

if __name__ == "__main__":
    main()
