import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress

def draw_plot():
    # Lecture des données
    df = pd.read_csv('epa-sea-level.csv')
    
    # Nuage de points
    plt.scatter(df['Year'], df['CSIRO Adjusted Sea Level'])
    
    # 1ʳᵉ régression : toutes les années
    slope, intercept, r_value, p_value, std_err = linregress(df['Year'], df['CSIRO Adjusted Sea Level'])
    years_extended = list(range(1880, 2051))
    plt.plot(years_extended, slope * years_extended + intercept, 'r', label='Best fit line (all data)')
    
    # 2ᵉ régression : à partir de l'an 2000
    df_recent = df[df['Year'] >= 2000]
    slope2, intercept2, r_value2, p_value2, std_err2 = linregress(df_recent['Year'], df_recent['CSIRO Adjusted Sea Level'])
    years_extended2 = list(range(2000, 2051))
    plt.plot(years_extended2, slope2 * years_extended2 + intercept2, 'g', label='Best fit line (since 2000)')
    
    # Étiquettes et titre
    plt.xlabel('Year')
    plt.ylabel('Sea Level (inches)')
    plt.title('Rise in Sea Level')
    plt.legend()
    
    # Sauvegarde et retour de la figure
    plt.savefig('sea_level_plot.png')
    return plt.gcf()