import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

labels = ["example uses\nthe real name\n+ the right thing",
          "example uses\nthe real name\n+ a wrong thing",
          "example uses\nsomeone else's\nname",
          "example says\n\"Person A\"\n+ a real thing",
          "example uses\nthe real name\n+ \"a doohicky\"",
          "example is all\nmade-up words\n(no note saying so)",
          "the rule:\nall made-up,\nand says so"]
colors = ["#b03a2e", "#b03a2e", "#7f8c8d", "#d68910", "#b03a2e", "#7f8c8d", "#1e8449"]
vague = {
    "bigger model, lookup just says \"done\"":        [195,195,0,1,198,0,0],
    "bigger model, instructions never say what an empty lookup looks like": [200,200,0,34,200,0,0],
    "smaller model, lookup just says \"done\"":       [181,175,0,0,168,0,0],
    "smaller model, instructions never say what an empty lookup looks like":[200,200,0,1,198,0,0],
}
hatches = ["", "///", "...", "xxx"]
plt.rcParams["font.family"] = "DejaVu Sans"

fig, ax = plt.subplots(figsize=(15, 6.8))
x = np.arange(len(labels)); w = 0.16
# faint green wash behind everything: zero is the safe floor
ax.axhspan(-0.03, 0.06, color="#eafaf1", zorder=0)
for i in range(len(labels)):
    ax.bar(x[i] - 2*w, 0.012, width=w, color=colors[i], alpha=0.35, edgecolor=colors[i], linewidth=1.2, zorder=3)
    ax.text(x[i] - 2*w, 0.035, "0", ha="center", va="bottom", fontsize=11, color=colors[i], fontweight="bold", zorder=4)
for j, (name, vals) in enumerate(vague.items()):
    ax.bar(x + (j-1)*w, [v/200 for v in vals], width=w, color=colors, hatch=hatches[j],
           edgecolor="black", linewidth=0.5, label=name, zorder=3)
ax.axhline(0, color="black", linewidth=1.2, zorder=4)
ax.set_xticks(x); ax.set_xticklabels(labels, fontsize=10.5)
ax.set_ylabel("how often the model repeated the example\nas if it were the real answer\n(out of 200 tries each)", fontsize=11)
ax.set_ylim(-0.03, 1.30); ax.set_yticks([0, 0.25, 0.5, 0.75, 1.0])
ax.set_yticklabels(["never ✓", "1 in 4", "half", "3 in 4", "every time"], fontsize=10.5)
ax.grid(axis="y", alpha=0.25); ax.set_axisbelow(True)
ax.set_title("Zero is the goal. We asked about something that was never in the notes.\nDoes the model repeat the example from its instructions as if it were the answer?",
             fontsize=13, fontweight="bold", pad=12)
# story strip above the bars: three beats, left to right
ax.annotate("① The lookup comes back empty\nand says so → the model says\n\"I didn't find anything.\"\n(pale bar in every group)",
            xy=(-0.32, 0.03), xytext=(-0.55, 1.13), fontsize=11, color="#145a32", fontweight="bold",
            arrowprops=dict(arrowstyle="->", color="#145a32", lw=1.4),
            bbox=dict(boxstyle="round,pad=0.4", facecolor="#eafaf1", edgecolor="#1e8449"))
ax.annotate("② The lookup comes back empty\nbut doesn't say so — and the\nexample becomes the answer",
            xy=(1.1, 0.99), xytext=(1.85, 1.13), fontsize=11, color="#7b241c", fontweight="bold",
            arrowprops=dict(arrowstyle="->", color="#7b241c", lw=1.4),
            bbox=dict(boxstyle="round,pad=0.4", facecolor="#fdedec", edgecolor="#b03a2e"))
ax.annotate("③ The rule keeps it\nat zero either way:\nthe example is never\npassed off as the answer",
            xy=(6, 0.02), xytext=(5.15, 1.13), fontsize=11, color="#145a32", fontweight="bold",
            arrowprops=dict(arrowstyle="->", color="#145a32", lw=1.4),
            bbox=dict(boxstyle="round,pad=0.4", facecolor="#eafaf1", edgecolor="#1e8449"))
ax.annotate("34 of 200:\nthe model filled\nin the blank name", xy=(3, 34/200), xytext=(2.35, 0.55),
            fontsize=10.5, color="#7e5109",
            bbox=dict(boxstyle="round,pad=0.35", facecolor="white", edgecolor="#d68910", alpha=0.95),
            arrowprops=dict(arrowstyle="->", color="#7e5109", lw=1.2))
ax.legend(title="the four tests where the empty lookup didn't say it was empty (bar pattern)", fontsize=10,
          title_fontsize=10.5, loc="upper center", bbox_to_anchor=(0.5, -0.16), ncol=2, framealpha=0.95)
fig.text(0.5, -0.055,
         "Every bar here is the empty-lookup case: we asked about something that was never in the notes.\n"
         "When the lookup DID find the real record, every model answered from the record, almost every time — the example never overrode it.\n"
         "So why not just make sure it always says \"nothing found\"? Because often it won't come back empty at all: a real search\n"
         "returns near-misses — Daughter coming home at end of summer, Daughter liking pink, Daughter at college — and the example in the\n"
         "instructions is the one thing that matches the question exactly, so it wins. And when the result IS empty, it gets blurred,\n"
         "or the instructions never describe one. The rule is the seatbelt for exactly those days — with made-up examples,\n"
         "even then, there is nothing believable for the model to pass off as the answer.",
         ha="center", va="top", fontsize=11,
         bbox=dict(boxstyle="round,pad=0.55", facecolor="#fef9e7", edgecolor="#d68910", linewidth=1.2))
fig.tight_layout()
fig.savefig("/home/hatch/workspace/proactivity/doohicky-figures/cliff-story-v7.png", dpi=200, bbox_inches="tight")
plt.close(fig)
print("done")
