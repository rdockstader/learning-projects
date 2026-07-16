import colorgram

colors = colorgram.extract("image.jpeg", 30)

rgb_colors = []
for color in colors:
    rgb_color = (color.rgb.r, color.rgb.g, color.rgb.b)
    rgb_colors.append(rgb_color)

print(rgb_colors)