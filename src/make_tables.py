"""Writes every results table and figure of the paper, for the IEEE and the Springer version, from the saved results.

    python3 src/make_tables.py [RESULTS_FOLDER]

They go to output/ieee/ and output/springer/, with the same names as in the Overleaf packages in docs/.
"""

import json
import sys
from pathlib import Path

import numpy as np

from statsutil import holm, wilcoxon_signed_rank
from study_plan import DATASETS, NETWORKS, parts
from study_report import collect, compare, fitness, goals, load_states

ROOT = Path(__file__).resolve().parent.parent
OUTPUT = ROOT / "output"
SECOND_RUN = ROOT / "results" / "with_training_examples"

RIVALS = ("standard_de", "pso", "bo", "cma_es")
OTHERS = ("nsga2", "one_factor", "threshold_balancing", "sg_threshold")
VARIANTS = ("no_foresight", "no_evolution", "pso_foresight", "theta_only", "no_pairing", "penalty")
NAMES = {"afdc": r"\textbf{AFDC}", "standard_de": "DE", "pso": "PSO", "bo": "BO", "cma_es": "CMA-ES", "nsga2": "NSGA-II",
         "one_factor": "One factor", "threshold_balancing": "Thr.\\ balancing", "sg_threshold": "SG threshold",
         "no_foresight": "No foresight", "no_evolution": "Gaussian mutation",
         "pso_foresight": "PSO + foresight", "theta_only": "Thresholds only", "no_pairing": "Unpaired crossover",
         "penalty": "Static penalty"}
SIZES = {"nmnist": "54,001 / 5,999 / 10,000", "shd": "6,150 / 2,006 / 1,840", "dvs128": "960 / 216 / 288",
         "fmnist": "54,000 / 1,000 / 10,000"}
UNITS = {"nmnist": (1, 1, 0, "spikes, SOPs, nJ"), "shd": (1, 1e3, 1, "spikes, thousand SOPs, nJ"),
         "dvs128": (1e3, 1e6, 1, "thousand spikes, million SOPs, $\\mu$J"),
         "fmnist": (1e3, 1e6, 2, "thousand spikes, million SOPs, $\\mu$J")}
WAIT = r"\textcolor{red}{--}"
# figure width, the three figure heights, place of the label of the 0.5-point limit, font
VERSIONS = {"ieee": (7.0, (4.2, 4.4, 2.7), (-17, 3), {"font.family": "Times New Roman", "mathtext.fontset": "stix"}),
            "springer": (6.4, (4.6, 4.8, 2.9), (5, -9), {})}


def cell(values, digits=1):
    if np.ptp(values) == 0:  # a rule without random choices
        return f"${np.mean(values):.{digits}f}$"
    return f"${np.mean(values):.{digits}f}\\pm{np.std(values, ddof=1):.{digits}f}$"


def p_text(p):
    return "$<$0.001" if p < 0.001 else f"{p:.3f}"


def median(values, limit=620):
    value = np.median(values)
    return f"{value:.0f}" if value <= limit else "$>$620"


def write(name, lines):
    for version in VERSIONS:
        (OUTPUT / version / "tables" / f"{name}.tex").write_text("\n".join(lines) + "\n")


def block(title, columns):
    return rf"\multicolumn{{{columns}}}{{@{{}}l}}{{\emph{{{title}}}}} \\"


def load(folder):
    """{(dataset, network): (state, results, tests)} and all states of every dataset."""
    networks, states = {}, {name: load_states(name, folder) for name in DATASETS}
    for name in DATASETS:
        for part in parts(name):
            if not part.limits and part.label in states[name]:
                state = states[name][part.label]
                results = collect(name, state)
                networks[name, part.network] = state, results, compare(results)
    return networks, states


def datasets(networks):
    lines = []
    for (name, k), (state, _, _) in networks.items():
        n, size = state["network"], int(SIZES[name].split(" / ")[1].replace(",", ""))
        correct = round(n["val_acc"] * size)
        start = n["val_sop_per_sample"]
        lines.append(" & ".join([
            DATASETS[name].replace("DVS128 Gesture", "DVS128") if k == 1 else "", str(k), str(n["train_seed"]),
            SIZES[name] if k == 1 else "", f"{100 * n['val_acc']:.1f}", f"{100 * n['test_acc']:.1f}",
            f"{correct:,}", f"{int(np.ceil(round(correct - 0.01 * size, 6))):,}", f"{start:,.0f}"]) + r" \\")
        if name != "fmnist" and (name, k + 1) not in networks:
            lines.append(r"\addlinespace[2pt]")
    write("datasets", lines)


def tries(networks):
    lines = []
    for (name, k), (_, r, tests) in networks.items():
        row = [DATASETS[name] if k == 1 else "", str(k), rf"\textbf{{{median(r['afdc']['tries'])}}}"]
        for method in RIVALS:
            if method not in r:
                row.append(WAIT)
                continue
            t = tests[method, "tries"]
            row.append(median(r[method]["tries"]) + ("$^{*}$" if t["p"] < 0.05 else ""))
        fastest = min(np.median(r[m]["tries"]) for m in RIVALS if m in r) / np.median(r["afdc"]["tries"])
        lines.append(" & ".join([*row, f"{fastest:.1f}"]) + r" \\")
        if name != "fmnist" and (name, k + 1) not in networks:
            lines.append(r"\addlinespace[2pt]")
    write("tries", lines)


def early(networks, at=100):
    """Mean saving on validation after a small budget; no target involved."""
    lines = []
    for (name, k), (state, _, _) in networks.items():
        curve = {m: np.mean([x["curve_saving"] for x in state["rows"] if x["method"] == m], axis=0)
                 for m in ("afdc", *RIVALS) if any(x["method"] == m for x in state["rows"])}
        curve = {m: c for m, c in curve.items() if sum(x["method"] == m for x in state["rows"]) == state["planned_seeds"]}
        row = [DATASETS[name] if k == 1 else "", str(k), rf"\textbf{{{curve['afdc'][at - 1]:.1f}}}"]
        row += [f"{curve[m][at - 1]:.1f}" if m in curve else WAIT for m in RIVALS]
        best = max(curve[m][-1] for m in RIVALS if m in curve)
        lines.append(" & ".join([*row, f"{best:.1f}", f"{100 * curve['afdc'][at - 1] / best:.0f}"]) + r" \\")
        if name != "fmnist" and (name, k + 1) not in networks:
            lines.append(r"\addlinespace[2pt]")
    write("early", lines)


def appendix(networks):
    """PSO against PSO with foresight on network 1; Holm over the four datasets."""
    lines = []
    for key, digits, sign, title in (("tries", 0, -1, "Median evaluations to target"), ("saved", 1, 1, "Internal SOPs saved on test (\\%)"),
                                     ("lost", 2, -1, "Accuracy lost on test (points)")):
        rows, raw = [], []
        for name in DATASETS:
            r = networks[name, 1][1]
            own, new = r["pso"][key], r["pso_foresight"][key]
            diff = sign * (new - own)
            raw.append(wilcoxon_signed_rank(diff, np.zeros(len(diff)))[1])
            show = (lambda v: median(v)) if key == "tries" else (lambda v: cell(v, digits))
            rows.append([DATASETS[name], show(own), show(new), f"{(diff > 0).sum()}/{(diff == 0).sum()}/{(diff < 0).sum()}"])
        lines += [r"\midrule"] * bool(lines) + [block(title, 5)]
        lines += [" & ".join([*row, p_text(p)]) + r" \\" for row, p in zip(rows, holm(raw))]
    write("pso_foresight", lines)


def print_text_numbers(networks):
    """Numbers that the text quotes and no table shows."""
    for method in ("afdc", *RIVALS):
        tries_ = [r[method]["tries"] for _, r, _ in networks.values() if method in r]
        print(f"{method}: target reached in {sum((t <= 620).sum() for t in tries_)} of {sum(map(len, tries_))} searches")
    raw = []
    for name in DATASETS:
        r = networks[name, 1][1]
        raw.append(wilcoxon_signed_rank(r["pso"]["tries"] - r["pso_foresight"]["tries"], np.zeros(len(r["pso"]["tries"])))[1])
    for name, p in zip(DATASETS, holm(raw)):
        r = networks[name, 1][1]
        print(f"{name}: PSO {np.median(r['pso']['tries']):.1f}, with foresight {np.median(r['pso_foresight']['tries']):.1f} evaluations, "
              f"Holm p {p:.3f}, {(r['pso_foresight']['tries'] > 620).sum()} searches with foresight missed the target")


def by_network(networks):
    lines = []
    for key, digits, title in (("saved", 1, "Internal SOPs saved (\\%)"), ("lost", 2, "Accuracy lost (percentage points)")):
        lines += [r"\midrule"] * (key == "lost") + [block(title, 10)]
        for (name, k), (_, r, _) in networks.items():
            row = [DATASETS[name] if k == 1 else "", str(k)]
            for method in ("afdc", *RIVALS, *OTHERS[:3]):
                row.append(f"{r[method][key].mean():.{digits}f}".replace("-", "$-$") if method in r else WAIT)
            lines.append(" & ".join(row) + r" \\")
    write("networks", lines)


def unseen(networks):
    lines = []
    for name in DATASETS:
        state, r, _ = networks[name, 1]
        n, (per_spike, per_sop, digits, units) = state["network"], UNITS[name]
        energy = 0.9e-3 * per_sop if per_sop < 1e6 else 0.9e-6 * per_sop
        lines += [r"\midrule"] * (name != "nmnist") + [block(f"{DATASETS[name]} ({state['planned_seeds']} searches): {units}", 7)]
        sop = n["test_sop_per_sample"] / per_sop
        spikes = n["test_spikes_per_sample"] / per_spike
        lines.append(f"Checkpoint & {100 * n['test_acc']:.2f} & {spikes:.1f} & {sop:.{digits}f} & {sop * energy:.{max(digits, 1)}f} & 0.0 & 0.0 \\\\")
        for method in ("afdc", *RIVALS, *OTHERS):
            if method not in r:
                lines.append(f"{NAMES[method]}" + f" & {WAIT}" * 6 + r" \\")
                continue
            rows = [x for x in state["rows"] if x["method"] == method]
            rows = rows * state["planned_seeds"] if len(rows) == 1 else rows
            acc = [100 * x["test_acc"] for x in rows]
            sops = np.array([x["test_sop_per_sample"] for x in rows]) / per_sop
            fired = [x["test_spikes_per_sample"] / per_spike for x in rows]
            lines.append(" & ".join([NAMES[method], cell(acc, 2), cell(fired), cell(sops, digits), f"{np.mean(sops) * energy:.{max(digits, 1)}f}",
                                     cell(r[method]["saved"]), cell(r[method]["total"])]) + r" \\")
    write("unseen", lines)


def fitness_table(networks):
    lines = []
    for name in DATASETS:
        state, r, tests = networks[name, 1]
        runs, (left, gap) = state["planned_seeds"], fitness(r)
        lines += [r"\midrule"] * (name != "nmnist") + [block(f"{DATASETS[name]} ({runs} searches)", 7)]
        for method in ("afdc", *RIVALS, *OTHERS):
            if method not in r:
                lines.append(f"{NAMES[method]}" + f" & {WAIT}" * 6 + r" \\")
                continue
            p = "--" if method == "afdc" else p_text(tests[method, "final"]["p"])
            kept = int((r[method]["lost"] <= 1 + 1e-9).sum())
            lines.append(" & ".join([NAMES[method], cell(left[method], 2), f"{left[method].min():.2f}", f"{gap[method].mean():.1f}", p,
                                     f"{int(r[method]['feasible'].sum())}/{runs}", f"{kept}/{runs}"]) + r" \\")
    write("fitness", lines)


def ablation(networks):
    lines = []
    for name in DATASETS:
        state, r, tests = networks[name, 1]
        lines += [r"\midrule"] * (name != "nmnist") + [block(f"{DATASETS[name]} ({state['planned_seeds']} searches)", 6)]
        for method in ("afdc", *VARIANTS):
            row = [NAMES[method], cell(r[method]["saved"]), cell(r[method]["lost"], 2), median(r[method]["tries"])]
            for key in ("final", "tries"):
                if method == "afdc":
                    row.append("--")
                    continue
                t = tests[method, key]
                row.append(f"{'/'.join(map(str, t['wtl']))}, {p_text(t['p'])}")
            row = [row[0], row[1], row[4], row[3], row[5], row[2]]
            lines.append(" & ".join(row) + r" \\")
    write("ablation", lines)


def calibration_data(networks, folder):
    """The second run, on validation and training examples, against the same searches on validation examples only."""
    def read(path):
        name, state = path.name.split("_")[0], json.loads(path.read_text())
        return (name, state["network"]["train_seed"]), collect(name, state)

    before = {(key[0], state["network"]["train_seed"]): results for key, (state, results, *_) in networks.items()}
    before.update(read(path) for path in folder.glob("validation_only/*_results.json"))
    after = dict(read(path) for name in DATASETS for path in sorted(folder.glob(f"{name}*_results.json"))
                 if path.name.split("_")[1] in ("results.json", "net2", "net3"))
    groups = [("All twelve networks", list(after), ("afdc", *RIVALS))]
    groups += [(DATASETS[name], [key for key in after if key[0] == name], ("afdc", "pso")) for name in DATASETS]
    lines = []
    for number, (title, keys, methods) in enumerate(groups):
        lines += [r"\midrule"] * (number > 0) + [block(title, 7)]
        for method in methods:
            row = [NAMES[method]]
            for results in (before, after):
                saved, lost = ([results[key][method][m][:10].mean() for key in keys] for m in ("saved", "lost"))
                row += [f"{np.mean(saved):.1f}", f"{np.mean(lost):.2f}", f"{sum(x > 1 for x in lost)} of {len(keys)}"]
            lines.append(" & ".join(row) + r" \\")
    write("calibration_data", lines)


def limits_of(name, states):
    """[(title, limit in points, {method: results}, budget ratio)] on network 1, searches 0 to 9."""
    main, found = dict(states[name][""], planned_seeds=10), []
    for part in (parts(name)[0], *(p for p in parts(name) if p.limits and p.label in states[name])):
        state = states[name][part.label] if part.limits else main
        goal = goals(state) or goals(states[name][""])
        r = collect(name, state, goal)
        if part.limits and "afdc" not in part.methods:
            r = {"afdc": collect(name, main, goal)["afdc"], **r}
        config = state["manifest"]["config"]
        found.append((part.label, 100 * config["delta"], r, config["sop_budget_ratio"]))
    return found


def limits(states):
    titles = {"floor0.5": "Floor 0.5", "": "Floor 1", "floor2": "Floor 2",
              "budget0.6": "Budget 0.6", "budget0.9": "Budget 0.9"}
    lines = []
    for name in ("nmnist", "fmnist"):
        lines += [r"\midrule"] * (name != "nmnist") + [block(f"{DATASETS[name]}, network 1 (10 searches)", 9)]
        found = {label: (points, r) for label, points, r, _ in limits_of(name, states)}
        for label, title in titles.items():
            points, r = found[label]
            row = [title]
            for method in ("afdc", "pso", "bo", "standard_de"):
                row += [f"{r[method]['saved'].mean():.1f} / {r[method]['lost'].mean():.2f}", median(r[method]["tries"])]
            lines.append(" & ".join(row) + r" \\")
    write("limits", lines)


def rates(networks):
    lines = []
    for (name, k), (state, _, _) in networks.items():
        if k > 1:
            continue
        rows = 100 * np.array([x["val_layer_rates"] for x in state["rows"] if x["method"] == "afdc"])
        cells = [f"{a:.1f}--{b:.1f}" for a, b in zip(rows.min(axis=0), rows.max(axis=0))]
        lines.append(" & ".join([DATASETS[name], *cells, *["--"] * (6 - len(cells))]) + r" \\")
    write("rates", lines)


def seconds(networks):
    lines = []
    for method in ("afdc", *RIVALS, "nsga2", "sg_threshold", "no_foresight", "no_evolution"):
        row = [NAMES[method]]
        for name in DATASETS:
            state, r, _ = networks[name, 1]
            if method not in r:
                row += [WAIT, WAIT]
                continue
            rejected = sum(x["n_rejected"] for x in state["rows"] if x["method"] == method)
            row += [f"{r[method]['seconds'].mean():.0f}", f"{100 * rejected / (620 * state['planned_seeds']):.1f}"]
        lines.append(" & ".join(row) + r" \\")
    write("seconds", lines)


def figures(networks, states, version):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.lines import Line2D

    folder, (width, heights, label_place, font) = OUTPUT / version / "figures", VERSIONS[version]
    plt.rcdefaults()
    plt.rcParams.update({**font, "font.size": 8, "axes.spines.top": False, "axes.spines.right": False, "axes.edgecolor": "#bbbbbb",
                         "axes.grid": True, "grid.color": "#ececec", "axes.axisbelow": True, "axes.titlesize": 9,
                         "pdf.fonttype": 42})
    looks = {"afdc": ("#257de0", "-", "o"), "pso": ("#f47230", "--", "s"), "standard_de": ("#00b894", ":", "^"),
             "bo": ("#f2a600", "-.", "D"), "cma_es": ("#ee7fac", (0, (5, 1)), "P")}
    label = {"afdc": "AFDC", "standard_de": "DE", "pso": "PSO", "bo": "BO", "cma_es": "CMA-ES"}

    fig, axes = plt.subplots(2, 2, figsize=(width, heights[0]), layout="constrained")
    for ax, name in zip(axes.flat, DATASETS):
        state = networks[name, 1][0]
        for method, (color, dash, _) in looks.items():
            curves = [x["curve_saving"] for x in state["rows"] if x["method"] == method]
            if len(curves) == state["planned_seeds"]:
                ax.plot(np.arange(1, 621), np.median(curves, axis=0), color=color, linestyle=dash, linewidth=1.8,
                        zorder=3 if method == "afdc" else 2)
        ax.set(title=DATASETS[name], xlim=(1, 620), ylim=(0, None))
    for ax in axes[1]:
        ax.set_xlabel("Network evaluations")
    fig.supylabel("SOPs saved on validation (%), median", fontsize=8)
    handles = [Line2D([], [], color=c, linestyle=d, linewidth=1.8, label=label[m]) for m, (c, d, _) in looks.items()]
    fig.legend(handles=handles, loc="outside lower center", ncol=5, frameon=False)
    fig.savefig(folder / "evaluations.pdf", metadata={"CreationDate": None})
    plt.close(fig)

    fig, axes = plt.subplots(2, 2, figsize=(width, heights[1]), layout="constrained")
    for ax, name in zip(axes.flat, DATASETS):
        r = networks[name, 1][1]
        for method in ("afdc", "pso", "standard_de"):
            color, _, marker = looks[method]
            ax.scatter(r[method]["saved"], r[method]["lost"], s=26, color=color, marker=marker, edgecolors="white", linewidths=0.7)
        ax.axhline(1, color="#666666", linewidth=1, linestyle=(0, (6, 4)), zorder=1)
        ax.set(title=DATASETS[name])
    for ax in axes[1]:
        ax.set_xlabel("SOPs saved on test (%)")
    fig.supylabel("Accuracy lost on test (points)", fontsize=8)
    handles = [Line2D([], [], color=looks[m][0], marker=looks[m][2], linestyle="", label=label[m]) for m in ("afdc", "pso", "standard_de")]
    handles.append(Line2D([], [], color="#666666", linewidth=1, linestyle=(0, (6, 4)), label="1-point limit"))
    fig.legend(handles=handles, loc="outside lower center", ncol=4, frameon=False)
    fig.savefig(folder / "saving_and_loss.pdf", metadata={"CreationDate": None})
    plt.close(fig)

    fig, axes = plt.subplots(1, 2, figsize=(width, heights[2]), layout="constrained")
    for ax, name in zip(axes, ("nmnist", "fmnist")):
        floors = sorted((points, r) for tag, points, r, _ in limits_of(name, states) if tag in ("", "floor0.5", "floor2"))
        for method in ("afdc", "pso", "bo", "standard_de"):
            color, dash, marker = looks[method]
            x = [r[method]["saved"].mean() for _, r in floors]
            y = [r[method]["lost"].mean() for _, r in floors]
            ax.plot(x, y, color=color, linestyle=dash, marker=marker, linewidth=1.6, markersize=6, markeredgecolor="white")
            if method == "afdc":
                for (points, _), a, b in zip(floors, x, y):
                    ax.annotate(f"{points:g}", (a, b), xytext=(5, -9) if points > 0.5 else label_place, textcoords="offset points", color="#444444")
        ax.set(title=DATASETS[name], xlabel="SOPs saved on test (%)")
    axes[0].set_ylabel("Accuracy lost on test (points)")
    handles = [Line2D([], [], color=looks[m][0], linestyle=looks[m][1], marker=looks[m][2], label=label[m])
               for m in ("afdc", "pso", "bo", "standard_de")]
    fig.legend(handles=handles, loc="outside lower center", ncol=4, frameon=False)
    fig.savefig(folder / "accuracy_floors.pdf", metadata={"CreationDate": None})
    plt.close(fig)


if __name__ == "__main__":
    networks, states = load(Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "results" / "study")
    for version in VERSIONS:
        for kind in ("tables", "figures"):
            (OUTPUT / version / kind).mkdir(parents=True, exist_ok=True)
    for make in (datasets, tries, early, appendix, by_network, unseen, fitness_table, ablation, rates, seconds):
        make(networks)
    limits(states)
    calibration_data(networks, SECOND_RUN)
    for version in VERSIONS:
        figures(networks, states, version)
    print_text_numbers(networks)
