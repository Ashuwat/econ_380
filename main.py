import matplotlib.pyplot as plt
import numpy as np

plt.style.use('seaborn-v0_8-whitegrid')
plt.rcParams.update({
    'font.size': 10,
    'axes.labelsize': 12,
    'axes.titlesize': 13,
    'figure.titlesize': 14,
    'text.usetex': False
})

def plot_ui_discrepancy():
    labels = [
        "National Survey\n(Hertel-Fernandez & Gould-Werth)", 
        "Washington Admin Records\n(Lachowska et al.)"
    ]
    rates = [26, 4] 

    fig, ax = plt.subplots(figsize=(8, 6))
    colors = ['#4c72b0', '#c44e52']
    bars = ax.bar(labels, rates, color=colors, width=0.5, edgecolor='black', alpha=0.8)

    ax.set_ylabel("Reported Contestation Rate (%)")
    ax.set_title("UI Contestation: Informal Discouragement vs. Formal Adjudication")
    
    ax.set_ylim(0, 50)

    for bar in bars:
        height = bar.get_height()
        ax.annotate(f'{height}%',
                    xy=(bar.get_x() + bar.get_width() / 2, height),
                    xytext=(0, 5), 
                    textcoords="offset points",
                    ha='center', va='bottom', fontweight='bold')

    plt.figtext(0.5, -0.05, 
                "Note: Survey data captures informal practices and psychological burdens (stress/disrespect)\n"
                "not reflected in official state records. WA is considered exceptionally claimant-friendly.", 
                wrap=True, horizontalalignment='center', fontsize=9, style='italic')

    plt.tight_layout()
    plt.show()

def plot_did_mariel():
    years = np.arange(1977, 1984)

    control_trend = 1.8 + (years - 1977) * 0.05
    
    miami_trend = 1.7 + (years - 1977) * 0.05
    miami_trend[years >= 1980] -= 0.15 # Simulating treatment effect

    plt.figure(figsize=(10, 6))
    plt.plot(years, control_trend, label='Control Group (Synthetic)', marker='o', linestyle='-', color='navy')
    plt.plot(years, miami_trend, label='Miami (Treatment)', marker='s', linestyle='-', color='darkred')

    plt.axvline(x=1980, color='gray', linestyle='--', linewidth=1.5)
    plt.text(1979.8, 2.3, 'Mariel Boat Lift (1980)', rotation=90, verticalalignment='top', fontweight='bold')

    plt.xlabel("Year")
    plt.ylabel("Labor Market Outcome")
    plt.title("Difference-in-Differences: Miami vs. Control Group Trends")
    plt.ylim(0, 2.5)
    plt.legend(frameon=True)
    plt.show()

def find_intersection(m1, b1, m2, b2):
    x = (b2 - b1) / (m1 - m2)
    y = m1 * x + b1
    return x, y

def plot_homogeneous_preferences():
    l_axis = np.linspace(0, 100, 100)
    
    m_s, b_s = 0.015, 0.5
    m_d, b_d = -0.015, 2.2
    
    l_star, w_star = find_intersection(m_s, b_s, m_d, b_d)

    plt.figure(figsize=(8, 6))
    plt.plot(l_axis, m_s * l_axis + b_s, label='$S$', color='forestgreen', linewidth=2)
    plt.plot(l_axis, m_d * l_axis + b_d, label='$D$', color='black', linewidth=2)

    plt.scatter(l_star, w_star, color='red', zorder=5)
    plt.annotate(f'($L^*, W^*$)', xy=(l_star, w_star), xytext=(l_star + 3, w_star + 0.1),
                 arrowprops=dict(arrowstyle='->', color='black'))

    plt.xlim(0, 100)
    plt.ylim(0, 2.5)
    plt.xlabel("$L$ (Labor)")
    plt.ylabel("$W$ (Wage)")
    plt.title("Compensating Differentials: Homogeneous Preferences")
    plt.legend()
    plt.show()

    def plot_segmented_preferences():
    l_axis = np.linspace(0, 100, 100)
    
    m_d, b_d = -0.015, 2.3
    demand = m_d * l_axis + b_d
    
    m_sa, b_sa = 0.01, 0.4
    m_sb, b_sb = 0.01, 0.9
    
    l_a, w_a = find_intersection(m_sa, b_sa, m_d, b_d)
    l_b, w_b = find_intersection(m_sb, b_sb, m_d, b_d)

    plt.figure(figsize=(8, 6))
    plt.plot(l_axis, demand, color='black', label='$D$ (Demand)', linewidth=2)
    plt.plot(l_axis, m_sa * l_axis + b_sa, label='$S_A$ (Low Risk)', color='royalblue', linestyle='--')
    plt.plot(l_axis, m_sb * l_axis + b_sb, label='$S_B$ (High Risk)', color='darkorange', linewidth=2)

    plt.scatter([l_a, l_b], [w_a, w_b], color='black', zorder=5)    
    plt.annotate('', xy=(25, w_b), xytext=(25, w_a),
                 arrowprops=dict(arrowstyle='<->', color='purple', lw=2))
    plt.text(27, (w_a + w_b)/2, 'Compensating\nDifferential ($W_B - W_A$)', 
             color='purple', fontweight='bold', verticalalignment='center')

    plt.xlim(0, 100)
    plt.ylim(0, 2.5)
    plt.xlabel("$L$ (Labor)")
    plt.ylabel("$W$ (Wage)")
    plt.title("Compensating Differentials: Segmented Risk Preferences")
    plt.legend()
    plt.show()



plot_did_mariel()
plot_ui_discrepancy()
plot_segmented_preferences()
