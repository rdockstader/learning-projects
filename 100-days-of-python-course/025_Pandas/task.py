import csv


# with open("weather_data.csv") as data_file:
#     data = csv.reader(data_file)
#     temps = []
#     for row in data:
#         if row[1] != "temp":
#             temps.append(row[1])


# print(temps)


import pandas

data = pandas.read_csv("weather_data.csv")

# print(data) 

# data_dict = data.to_dict()

# temp_list = data["temp"].to_list()
# avg_temp = sum(temp_list) / len(temp_list)
# print( "{:.2f}".format(avg_temp))

temp_data = data["temp"]
avg_temp = temp_data.mean()
max_temp = temp_data.max()

print(f"avg: {avg_temp:.2f} | max: {max_temp:.2f}")


# get data in a row
print(data[data.day == "Monday"])

print(data[data.temp == max_temp])

# create a dataframe
data_dict = {
    "students": ["Amy", "James", "Angela"],
    "scores": [76, 56, 65]
}

data = pandas.DataFrame(data_dict)
data.to_csv("new_data.csv")