from mplsoccer import Pitch
import matplotlib.pyplot as plt
x = [80, 85, 90, 70, 88, 92, 75, 78]
y = [40, 50, 30, 60, 45, 35, 55, 48]

# 1 = Goal, 0 = Miss
result = [1, 0, 1, 0, 0, 1, 0, 1]

# Shot importance (bigger = more dangerous shot)
xG = [0.3, 0.1, 0.5, 0.2, 0.15, 0.6, 0.25, 0.4]
pitch = Pitch(pitch_type="statsbomb",pitch_color="grass",line_color="black")
fig, ax = pitch.draw()
goal_label=False
miss_label=False
for i in range(len(x)):
    if result[i]==1:
        pitch.scatter(x[i],y[i],ax=ax,color="green",edgecolors="black",s=200,label="goal" if not goal_label else"" )
        goal_label=True
    else:
        pitch.scatter(x[i],y[i],ax=ax,color="white",edgecolors="black",s=200,label="missed"if not miss_label else"",)
        miss_label=True
plt.title("advanced shotmap")
plt.legend(loc="upper left")
plt.show()


