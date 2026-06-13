from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

def ensure_results_dir(path="results") -> Path:
    out = Path(path)
    out.mkdir(parents=True, exist_ok=True)
    return out

def save_line_plot(series, title, xlabel, ylabel, output_path):
    plt.figure(figsize=(10, 5))
    for name, values in series.items():
        plt.plot(values, label=name)
    plt.title(title)
    plt.xlabel(xlabel)
    plt.ylabel(ylabel)
    plt.legend()
    plt.tight_layout()
    plt.savefig(output_path, dpi=160)
    plt.close()

def save_bar_plot(labels, values, title, ylabel, output_path):
    plt.figure(figsize=(7, 5))
    plt.bar(labels, values)
    plt.title(title)
    plt.ylabel(ylabel)
    plt.tight_layout()
    plt.savefig(output_path, dpi=160)
    plt.close()
