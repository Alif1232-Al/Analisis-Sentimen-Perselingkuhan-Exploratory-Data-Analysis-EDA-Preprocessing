import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec
import numpy as np

plt.rcParams['font.size'] = 9
plt.rcParams['axes.titlesize'] = 10
plt.rcParams['axes.labelsize'] = 9

fig = plt.figure(figsize=(18, 14), facecolor='#1a1a2e')
fig.suptitle('ANALISIS SENTIMEN PERSELINGKUHAN - DASHBOARD AKHIR', 
             fontsize=16, fontweight='bold', color='white', y=0.98)

gs = gridspec.GridSpec(4, 4, hspace=0.45, wspace=0.35,
                       left=0.06, right=0.94, top=0.92, bottom=0.05)

colors_sentimen = ['#e74c3c', '#2ecc71']
colors_age = ['#3498db', '#e74c3c', '#f39c12', '#9b59b6', '#1abc9c']
colors_gender = ['#3498db', '#e74c3c', '#f39c12', '#9b59b6']
colors_factor = ['#e74c3c', '#f39c12', '#9b59b6', '#3498db', '#2ecc71']
colors_impact = ['#e74c3c', '#f39c12', '#9b59b6']

def style_ax(ax, title):
    ax.set_facecolor('#16213e')
    ax.set_title(title, color='white', fontweight='bold', pad=8)
    ax.tick_params(colors='white', labelsize=8)
    for spine in ax.spines.values():
        spine.set_color('#444')

# 1. Sentimen
ax1 = fig.add_subplot(gs[0, 0])
ax1.pie([65, 35], labels=['Negative', 'Positive'], autopct='%1.0f%%',
        colors=colors_sentimen, startangle=90, textprops={'color': 'white', 'fontsize': 9})
ax1.set_title('Distribusi Sentimen', color='white', fontweight='bold', pad=8)

# 2. Kelompok Umur
ax2 = fig.add_subplot(gs[0, 1])
age_labels = ['18-24', '25-34', '35-44', '45-54', '55+']
age_vals = [47, 25, 15, 8, 5]
bars = ax2.bar(age_labels, age_vals, color=colors_age, edgecolor='white', linewidth=0.5)
ax2.set_ylabel('% Aktivitas', color='white')
ax2.set_ylim(0, 55)
for b, v in zip(bars, age_vals):
    ax2.text(b.get_x() + b.get_width()/2, v + 1, f'{v}%', 
             ha='center', color='white', fontsize=8, fontweight='bold')
style_ax(ax2, 'Aktivitas per Kelompok Umur')

# 3. Kelas Sosial
ax3 = fig.add_subplot(gs[0, 2])
social = ['Menengah', 'Atas', 'Bawah']
social_vals = [60, 25, 15]
bars3 = ax3.barh(social, social_vals, color=['#3498db', '#e74c3c', '#2ecc71'], 
                 edgecolor='white', linewidth=0.5)
ax3.set_xlabel('% Dominasi', color='white')
ax3.set_xlim(0, 75)
for b, v in zip(bars3, social_vals):
    ax3.text(v + 1, b.get_y() + b.get_height()/2, f'{v}%', 
             va='center', color='white', fontsize=8, fontweight='bold')
style_ax(ax3, 'Dominasi Kelas Sosial')

# 4. Kepuasan Hubungan
ax4 = fig.add_subplot(gs[0, 3])
satisfaction = ['Rendah', 'Sedang', 'Tinggi']
sat_vals = [55, 30, 15]
wedges, texts, autotexts = ax4.pie(sat_vals, labels=satisfaction, autopct='%1.0f%%',
        colors=['#e74c3c', '#f39c12', '#2ecc71'], startangle=90, 
        textprops={'color': 'white', 'fontsize': 8})
for t in autotexts:
    t.set_fontweight('bold')
ax4.set_title('Tingkat Kepuasan Hubungan', color='white', fontweight='bold', pad=8)

# 5. Faktor Penyebab
ax5 = fig.add_subplot(gs[1, :2])
factors = ['Kepuasan\nRendah', 'Kurang\nKomunikasi', 'Narcissism\n& Dark Triad', 'Insecure\nAttachment']
factor_vals = [90, 85, 85, 65]
bars5 = ax5.bar(factors, factor_vals, color=colors_factor, edgecolor='white', linewidth=0.5)
ax5.set_ylabel('Skor Prediktor (%)', color='white')
ax5.set_ylim(0, 105)
for b, v in zip(bars5, factor_vals):
    ax5.text(b.get_x() + b.get_width()/2, v + 1.5, f'{v}%', 
             ha='center', color='white', fontsize=9, fontweight='bold')
style_ax(ax5, 'FAKTOR PENYEBAB PERSELINGKUHAN')

# 6. Perbedaan Gender
ax6 = fig.add_subplot(gs[1, 2:])
gender_cats = ['Seksual\n(Pria)', 'Emosional\n(Wanita)', 'Dampak\nPsikologis\n(Wanita)']
gender_vals = [75, 80, 90]
colors_g = ['#3498db', '#e74c3c', '#f39c12']
bars6 = ax6.bar(gender_cats, gender_vals, color=colors_g, edgecolor='white', linewidth=0.5)
ax6.set_ylabel('Persentase (%)', color='white')
ax6.set_ylim(0, 105)
for b, v in zip(bars6, gender_vals):
    ax6.text(b.get_x() + b.get_width()/2, v + 1.5, f'{v}%', 
             ha='center', color='white', fontsize=9, fontweight='bold')
style_ax(ax6, 'PERBEDAAN GENDER')

# 7. Dampak Psikologis
ax7 = fig.add_subplot(gs[2, 0])
categories = ['Korban', 'Pelaku', 'Hubungan']
cat_vals = [90, 70, 95]
colors_c = ['#e74c3c', '#f39c12', '#9b59b6']
bars7 = ax7.bar(categories, cat_vals, color=colors_c, edgecolor='white', linewidth=0.5)
ax7.set_ylabel('% Dampak', color='white')
ax7.set_ylim(0, 110)
for b, v in zip(bars7, cat_vals):
    ax7.text(b.get_x() + b.get_width()/2, v + 1.5, f'{v}%', 
             ha='center', color='white', fontsize=8, fontweight='bold')
style_ax(ax7, 'DAMPAK PSIKOLOGIS')

# 8. Multi-Faktor (radar chart)
ax8 = fig.add_subplot(gs[2, 1], projection='polar')
radar_labels = ['Individual\n(Kepribadian)', 'Relasional\n(Komunikasi)', 'Sosial\n(Lingkungan)', 
                'Teknologi', 'Emosional']
radar_vals = [85, 90, 70, 65, 80]
radar_vals_closed = radar_vals + [radar_vals[0]]
angles = np.linspace(0, 2 * np.pi, len(radar_labels), endpoint=False).tolist()
angles_closed = angles + [angles[0]]

ax8.fill(angles_closed, radar_vals_closed, color='#e74c3c', alpha=0.3)
ax8.plot(angles_closed, radar_vals_closed, color='#e74c3c', linewidth=2)
ax8.set_xticks(angles)
ax8.set_xticklabels(radar_labels, fontsize=7, color='white')
ax8.set_ylim(0, 100)
ax8.set_title('Multi-Faktor Penyebab', color='white', fontweight='bold', pad=15, fontsize=10)
ax8.set_facecolor('#16213e')
ax8.tick_params(colors='white')
ax8.spines['polar'].set_color('#444')

# 9. Kombinasi Faktor (stacked)
ax9 = fig.add_subplot(gs[2, 2:])
scenarios = ['Single\nFaktor', 'Dual\nFaktor', 'Multi\nFaktor\n(Kombinasi)']
stack_individual = [20, 35, 45]
stack_relasional = [10, 30, 35]
stack_sosial = [5, 15, 20]
x = np.arange(len(scenarios))
w = 0.5
ax9.bar(x, stack_individual, w, label='Individual', color='#3498db', edgecolor='white', linewidth=0.5)
ax9.bar(x, stack_relasional, w, bottom=stack_individual, label='Relasional', color='#e74c3c', edgecolor='white', linewidth=0.5)
ax9.bar(x, stack_sosial, w, bottom=[i+r for i,r in zip(stack_individual, stack_relasional)], 
        label='Sosial', color='#2ecc71', edgecolor='white', linewidth=0.5)
ax9.set_xticks(x)
ax9.set_xticklabels(scenarios, color='white', fontsize=8)
ax9.set_ylabel('% Kontribusi', color='white')
ax9.set_ylim(0, 110)
ax9.legend(fontsize=7, facecolor='#16213e', edgecolor='#444', labelcolor='white', loc='upper left')
style_ax(ax9, 'SKENARIO PERSELINGKUHAN')

# 10. Recommendations
ax10 = fig.add_subplot(gs[3, :])
ax10.axis('off')
ax10.set_facecolor('#1a1a2e')

recs = [
    ('1', 'Fokus KOMUNIKASI & KEPUASAN HUBUNGAN', '#e74c3c'),
    ('2', 'Kenali RED FLAGS sejak awal', '#f39c12'),
    ('3', 'Cari BANTUAN PROFESIONAL jika diperlukan', '#9b59b6'),
    ('4', 'Pemulihan butuh WAKTU - jangan terburu-buru', '#3498db'),
    ('5', 'Pendekatan INTERDISIPLINER (Psikologi + Teknologi)', '#2ecc71')
]

for i, (num, text, color) in enumerate(recs):
    x_pos = 0.02 + i * 0.196
    ax10.text(x_pos, 0.7, f'#{num}', fontsize=14, fontweight='bold', color=color, 
              transform=ax10.transAxes)
    ax10.text(x_pos + 0.04, 0.7, text, fontsize=8, color='white', transform=ax10.transAxes)
    
    ax10.text(x_pos, 0.25, '═══════════════════════', fontsize=6, color='#444', 
              transform=ax10.transAxes)

ax10.text(0.5, 0.95, 'RECOMMENDATIONS', fontsize=12, fontweight='bold', 
          color='white', ha='center', transform=ax10.transAxes)

ax10.text(0.5, 0.02, 'Perselingkuhan BUKAN karena satu faktor, melainkan KOMBINASI: Individual + Relasional + Sosial',
          fontsize=10, fontweight='bold', color='#f39c12', ha='center', 
          transform=ax10.transAxes,
          bbox=dict(boxstyle='round,pad=0.5', facecolor='#16213e', edgecolor='#f39c12', linewidth=2))

output = r'C:\Users\alifa\Downloads\website\final_dashboard.png'
plt.savefig(output, dpi=200, bbox_inches='tight', facecolor=fig.get_facecolor())
plt.close()
print(f'Saved: {output}')
