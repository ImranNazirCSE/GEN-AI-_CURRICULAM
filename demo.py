print ("hi")
import matplotlib.pyplot as plt

racer_name = ["Imran", "TTF Vasan", " Daring Dude", " Thala Ajith"]
race_timing = [21, 22, 26, 18]
exp = [0, 0, 0, 0.5]
c = ['blue', 'aqua', 'violet', 'deeppink']

plt.pie(
    race_timing,
    labels=racer_name,
    colors=c,
    explode=exp,
    shadow = True
    
)

plt.show()

