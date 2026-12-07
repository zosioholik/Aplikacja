import streamlit as st
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np

# Ustawienia strony Streamlit
st.set_page_config(page_title="Generator Świętego Mikołaja", layout="centered")

st.title("🎅 Interaktywny Generator Świętego Mikołaja")
st.write("Dostosuj wygląd Mikołaja za pomocą panelu bocznego, ustaw stopień grzeczności i pobierz swój obrazek!")

# Panel boczny - Kontrolki
st.sidebar.header("Ustawienia wyglądu")

# 1. Kolor ubrania
coat_color = st.sidebar.color_picker("Kolor płaszcza i czapki", "#d32f2f")

# 2. Kolor włosów i brody
beard_color = st.sidebar.color_picker("Kolor włosów i brody", "#f5f5f5")

# 3. Opcje worka z prezentami i grzeczności
show_bag = st.sidebar.checkbox("Dodaj worek z prezentami", value=True)
bag_color = st.sidebar.color_picker("Kolor worka", "#8d6e63")

# Suwak grzeczności przekładający się na liczbę prezentów
niceness = st.sidebar.slider("Poziom grzeczności dziecka (%)", min_value=0, max_value=100, value=70, step=10)
num_presents = int(niceness / 10)  # od 0 do 10 prezentów

# Funkcja generująca rysunek
def draw_santa(coat_color, beard_color, show_bag, bag_color, num_presents):
    fig, ax = plt.subplots(figsize=(8, 8))
    ax.set_xlim(-10, 10)
    ax.set_ylim(-10, 10)
    ax.set_aspect('equal')
    ax.axis('off')

    # Tło (zimowe niebo)
    ax.set_facecolor('#1a365d')
    fig.patch.set_facecolor('#1a365d')

    # Padający śnieg
    snow_x = [-8, -6, -3, 2, 5, 8, -7, -2, 3, 7, -5, 1, 6, -1, 4]
    snow_y = [7, 5, 8, 6, 7, 5, 2, 3, 1, 2, -2, -1, -3, -6, -5]
    ax.scatter(snow_x, snow_y, color='white', s=25, alpha=0.8)

    # Opcjonalny worek z prezentami i wystające z niego prezenty
    if show_bag:
        # Prezenty wystające z worka (rysujemy najpierw, pod workiem/wiązaniem)
        present_colors = ['#ffeb3b', '#29b6f6', '#ab47bc', '#66bb6a', '#ffa726', '#ec407a']
        np.random.seed(42)  # Zapewnia stałe rozmieszczenie dla wybranej liczby
        for i in range(num_presents):
            # Pozycje prezentów skupione wokół ujścia worka (-4.5, -1.5)
            px = -4.5 + np.random.uniform(-1.0, 1.0)
            py = -1.5 + np.random.uniform(-0.5, 0.8)
            size = np.random.uniform(0.6, 1.1)
            p_color = present_colors[i % len(present_colors)]
            
            # Pudełko prezentu
            rect = patches.Rectangle((px - size/2, py - size/2), size, size, facecolor=p_color, edgecolor='#37474f', zorder=1.1)
            ax.add_patch(rect)
            
            # Wstążka pozioma i pionowa
            ribbon_v = patches.Rectangle((px - 0.1, py - size/2), 0.2, size, color='#ff1744', zorder=1.2)
            ribbon_h = patches.Rectangle((px - size/2, py - 0.1), size, 0.2, color='#ff1744', zorder=1.2)
            ax.add_patch(ribbon_v)
            ax.add_patch(ribbon_h)

        # Główna część worka
        bag = patches.Ellipse((-4.5, -4), 4.5, 5, angle=20, facecolor=bag_color, edgecolor='#5d4037', linewidth=1.5, zorder=1)
        ax.add_patch(bag)
        # Wiązanie worka
        bag_tie = patches.Ellipse((-3.2, -2.2), 1.2, 0.6, angle=-10, facecolor='#ffeb3b', zorder=2)
        ax.add_patch(bag_tie)

    # 1. Tułów (Płaszcz)
    coat = patches.Wedge((0, -7), 7, 45, 135, color=coat_color)
    ax.add_patch(coat)

    # Futrzany pasek na dole płaszcza
    coat_trim = patches.Rectangle((-5, -7.2), 10, 0.8, facecolor='white', edgecolor='none', zorder=2)
    ax.add_patch(coat_trim)

    # Pas
    belt = patches.Rectangle((-4, -4.5), 8, 0.8, color='#212121', zorder=2)
    ax.add_patch(belt)
    
    # Klamra pasa
    buckle = patches.Rectangle((-1, -4.6), 2, 1, facecolor='#ffeb3b', edgecolor='#f57f17', linewidth=1.5, zorder=3)
    ax.add_patch(buckle)

    # 2. Włosy (wystające po bokach głowy, pod czapką)
    hair_left = patches.Circle((-2.2, 0.8), 0.9, color=beard_color, zorder=1)
    hair_right = patches.Circle((2.2, 0.8), 0.9, color=beard_color, zorder=1)
    ax.add_patch(hair_left)
    ax.add_patch(hair_right)

    # Twarz
    face = patches.Ellipse((0, 0), 5.5, 4.5, color='#ffdbac')
    ax.add_patch(face)

    # 3. Broda
    beard_main = patches.Wedge((0, -0.5), 3.2, 180, 360, color=beard_color, zorder=1.2)
    ax.add_patch(beard_main)
    beard_left_fringe = patches.Circle((-1.2, -1), 1.2, color=beard_color, zorder=1.2)
    beard_right_fringe = patches.Circle((1.2, -1), 1.2, color=beard_color, zorder=1.2)
    beard_bottom = patches.Circle((0, -1.8), 1.5, color=beard_color, zorder=1.2)
    ax.add_patch(beard_left_fringe)
    ax.add_patch(beard_right_fringe)
    ax.add_patch(beard_bottom)

    # 4. Oczy
    eye_left = patches.Circle((-1, 0.3), 0.3, color='#212121', zorder=2)
    eye_right = patches.Circle((1, 0.3), 0.3, color='#212121', zorder=2)
    ax.add_patch(eye_left)
    ax.add_patch(eye_right)

    # Błysk w oku
    sparkle_l = patches.Circle((-0.9, 0.4), 0.08, color='white', zorder=2.1)
    sparkle_r = patches.Circle((1.1, 0.4), 0.08, color='white', zorder=2.1)
    ax.add_patch(sparkle_l)
    ax.add_patch(sparkle_r)

    # Brwi
    eyebrow_l = patches.Rectangle((-1.4, 0.8), 0.8, 0.25, angle=10, color=beard_color, zorder=2)
    eyebrow_r = patches.Rectangle((0.6, 0.9), 0.8, 0.25, angle=-10, color=beard_color, zorder=2)
    ax.add_patch(eyebrow_l)
    ax.add_patch(eyebrow_r)

    # Policzki
    cheek_l = patches.Circle((-1.8, -0.2), 0.5, color='#ff8a80', alpha=0.6, zorder=2)
    cheek_r = patches.Circle((1.8, -0.2), 0.5, color='#ff8a80', alpha=0.6, zorder=2)
    ax.add_patch(cheek_l)
    ax.add_patch(cheek_r)

    # Nos
    nose = patches.Ellipse((0, -0.1), 0.9, 0.7, color='#e57373', zorder=2.2)
    ax.add_patch(nose)

    # Wąsy
    mustache_l = patches.Ellipse((-0.8, -0.5), 1.6, 0.7, angle=-15, color=beard_color, zorder=2.5)
    mustache_r = patches.Ellipse((0.8, -0.5), 1.6, 0.7, angle=15, color=beard_color, zorder=2.5)
    ax.add_patch(mustache_l)
    ax.add_patch(mustache_r)

    # 5. Czapka
    hat_band = patches.Ellipse((0, 1.8), 5.4, 1.0, color='white', zorder=2)
    ax.add_patch(hat_band)
    hat_top = patches.Polygon([(-2.5, 2.0), (0, 6.0), (2.5, 2.0)], color=coat_color, zorder=1.5)
    ax.add_patch(hat_top)
    pompon = patches.Circle((0, 6.2), 0.7, color='white', zorder=2)
    ax.add_patch(pompon)

    return fig

# Wyświetlanie rysunku w Streamlit
fig = draw_santa(coat_color, beard_color, show_bag, bag_color, num_presents)
st.pyplot(fig)
