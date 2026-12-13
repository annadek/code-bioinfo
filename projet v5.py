import matplotlib.pyplot as plt
import math


# Open and read the input CSV file
with open("data_real.csv", "r") as f:
    lines = f.readlines()

# Uncomment the next line if the CSV file has a header row:
# lines = lines[1:]

# Lists for Antibiotic group (colon)
abxa_x = []
abxa_ymin = []
abxa_ymax = []
abxa_ymean = []
abxa_grouped = {}

for line in lines:
    row = line.strip()
    if not row:
        continue

    data = row.split(";")
    treatment = data[2].strip()
    sample_site = data[8].strip().lower()

    if treatment == "Antibiotic" and sample_site == "colon":
        x = int(data[5].strip())
        y = math.log10(float(data[9].strip().replace(",", ".")))
        abxa_grouped.setdefault(x, []).append(y)

for x in abxa_grouped.keys():
    vals = abxa_grouped[x]
    abxa_x.append(x)
    abxa_ymin.append(min(vals))
    abxa_ymax.append(max(vals))
    abxa_ymean.append(sum(vals) / len(vals))

print("Antibiotic:", abxa_x, abxa_ymin, abxa_ymax, abxa_ymean)

# Lists for Placebo group (colon)
abxp_x = []
abxp_ymin = []
abxp_ymax = []
abxp_ymean = []
abxp_grouped = {}

for line in lines:
    row = line.strip()
    if not row:
        continue

    data = row.split(";")
    treatment = data[2].strip()
    sample_site = data[8].strip().lower()

    if treatment == "Placebo" and sample_site == "colon":
        x = int(data[5].strip())
        y = math.log10(float(data[9].strip().replace(",", ".")))
        abxp_grouped.setdefault(x, []).append(y)

for x in abxp_grouped.keys():
    vals = abxp_grouped[x]
    abxp_x.append(x)
    abxp_ymin.append(min(vals))
    abxp_ymax.append(max(vals))
    abxp_ymean.append(sum(vals) / len(vals))

print("Placebo:", abxp_x, abxp_ymin, abxp_ymax, abxp_ymean)
f.close



# Lists for Antibiotic group (caecum)
abxc_a = []

for line in lines:
    row = line.strip()
    if not row:
        continue

    data = row.split(";")
    treatment = data[2].strip()
    sample_site = data[8].strip().lower()

    if treatment == "Antibiotic" and sample_site == "caecum":
        y = math.log10(float(data[9].strip().replace(",", ".")))
        abxc_a.append(y)

print("caecum antibiotic:", abxc_a)

# Lists for Placebo group (caecum)
abxc_p = []

for line in lines:
    row = line.strip()
    if not row:
        continue

    data = row.split(";")
    treatment = data[2].strip()
    sample_site = data[8].strip().lower()

    if treatment == "Placebo" and sample_site == "caecum":
        y = math.log10(float(data[9].strip().replace(",", ".")))
        abxc_p.append(y)

print("caecum placebo:", abxc_p)

# Lists for Antibiotic group (ileum)
abxi_a = []

for line in lines:
    row = line.strip()
    if not row:
        continue

    data = row.split(";")
    treatment = data[2].strip()
    sample_site = data[8].strip().lower()

    if treatment == "Antibiotic" and sample_site == "ileum":
        y = math.log10(float(data[9].strip().replace(",", ".")))
        abxi_a.append(y)

print("ileum antibiotic:", abxi_a)

# Lists for Placebo group (ileum)
abxi_p = []

for line in lines:
    row = line.strip()
    if not row:
        continue

    data = row.split(";")
    treatment = data[2].strip()
    sample_site = data[8].strip().lower()

    if treatment == "Placebo" and sample_site == "ileum":
        y = math.log10(float(data[9].strip().replace(",", ".")))
        abxi_p.append(y)

print("ileum placebo:", abxi_p)

# Graphic creation 1
figure, axes = plt.subplots(figsize=(9, 5))

# Drawing Antibiotic band and mean
axes.fill_between(
    abxa_x,
    abxa_ymin,
    abxa_ymax,
    color="red",
    alpha=0.2,
    label="Antibiotic range (min-max)",
)
axes.plot(
    abxa_x,
    abxa_ymean,
    color="red",
    linewidth=2,
    marker="o",
    label="Antibiotic mean",
)

# Drawing Placebo band and mean
axes.fill_between(
    abxp_x,
    abxp_ymin,
    abxp_ymax,
    color="blue",
    alpha=0.2,
    label="Placebo range (min-max)",
)
axes.plot(
    abxp_x,
    abxp_ymean,
    color="blue",
    linewidth=2,
    marker="s",
    label="Placebo mean",
)

# Axes labels, title, legend, and grid
axes.set_xlabel("Experimental day (day)")
axes.set_ylabel("Live bacteria count (counts_live_bacteria)")
axes.set_title("Fecal live bacteria (colon): Antibiotic vs Placebo")
axes.legend()
axes.grid(True, linestyle="--", alpha=0.5)
figure.tight_layout()

# Save image (make sure the target folder exists if you specify a subfolder)
figure.savefig("fecal_live_bacteria.png", dpi=200)
plt.show()


######
#box graph 2
axes.set_ylabel("log10(live bacteria/wet g)")
axes.set_title("Fecal live bacteria (colon): Antibiotic vs Placebo")
axes.legend()
axes.grid(True, linestyle="--", alpha=0.5)
figure.tight_layout()

# Save image (make sure the target folder exists if you specify a subfolder)
figure.savefig("fecal_live_bacteria.png", dpi=200)
plt.show()

# Graphic 2 creation (Caecum)
figure2, axes2 = plt.subplots(figsize=(7, 5))

box2 = axes2.boxplot(
    [abxc_p, abxc_a],
    positions=[1, 2],
    widths=0.2,
    patch_artist=True,
)

box2["boxes"][0].set_facecolor("blue")
box2["boxes"][0].set_alpha(0.3)
box2["boxes"][0].set_edgecolor("blue")

box2["boxes"][1].set_facecolor("red")
box2["boxes"][1].set_alpha(0.3)
box2["boxes"][1].set_edgecolor("red")

for median in box2["medians"]:
    median.set_color("black")

# Drawing individual points for Caecum
axes2.scatter([1] * len(abxc_p), abxc_p, color="blue", alpha=0.6, label="Placebo")
axes2.scatter([2] * len(abxc_a), abxc_a, color="red", alpha=0.6, label="Antibiotic")

# Axes labels, title, legend, and grid
axes2.set_xticks([1, 2])
axes2.set_xticklabels(["Placebo", "Antibiotic"])
axes2.set_xlabel("Treatment")
axes2.set_ylabel("log10(live bacteria/wet g)")
axes2.set_title("Caecal live bacteria")
axes2.legend()
axes2.grid(True, linestyle="--", alpha=0.5)
figure2.tight_layout()

figure2.savefig("caecal_live_bacteria.png", dpi=200)
plt.show()

# Graphic 3 creation (Ileum)
figure3, axes3 = plt.subplots(figsize=(7, 5))

box3 = axes3.boxplot(
    [abxi_p, abxi_a],
    positions=[1, 2],
    widths=0.2,
    patch_artist=True,
)

box3["boxes"][0].set_facecolor("blue")
box3["boxes"][0].set_alpha(0.3)
box3["boxes"][0].set_edgecolor("blue")

box3["boxes"][1].set_facecolor("red")
box3["boxes"][1].set_alpha(0.3)
box3["boxes"][1].set_edgecolor("red")

for median in box3["medians"]:
    median.set_color("black")

# Drawing individual points for Ileum
axes3.scatter([1] * len(abxi_p), abxi_p, color="blue", alpha=0.6, label="Placebo")
axes3.scatter([2] * len(abxi_a), abxi_a, color="red", alpha=0.6, label="Antibiotic")

# Axes labels, title, legend, and grid
axes3.set_xticks([1, 2])
axes3.set_xticklabels(["Placebo", "Antibiotic"])
axes3.set_xlabel("Treatment")
axes3.set_ylabel("log10(live bacteria/wet g)")
axes3.set_title("Ileal live bacteria")
axes3.legend()
axes3.grid(True, linestyle="--", alpha=0.5)
figure3.tight_layout()

figure3.savefig("ileal_live_bacteria.png", dpi=200)
plt.show()

f.close()