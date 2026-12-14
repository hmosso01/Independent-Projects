"""Signature plot style. Copy this file next to your notebooks and call apply_style()."""
import matplotlib as mpl
import matplotlib.pyplot as plt
import seaborn as sns


def apply_style(screen_dpi=120, save_dpi=300):
    # Base style: SciencePlots if installed (without LaTeX), otherwise matplotlib's default
    try:
        import scienceplots  # registers the 'science' styles
        plt.style.use(['science', 'no-latex'])
    except (ImportError, OSError):
        pass

    # Colorblind-safe palette
    sns.set_palette("colorblind")

    # Global parameters
    mpl.rcParams.update({
        'figure.dpi': screen_dpi,       # preview inside the notebook
        'savefig.dpi': save_dpi,        # saved files (README, report)
        'savefig.bbox': 'tight',
        'font.family': 'serif',
        'font.size': 12,
        'axes.titlesize': 14,
        'axes.labelsize': 12,
        'xtick.labelsize': 10,
        'ytick.labelsize': 10,
    })