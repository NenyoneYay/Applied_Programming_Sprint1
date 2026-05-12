import tarfile
import os
import csv
import shutil
import re
import numpy as np
import matplotlib.pyplot as plt


histogramDataPath = r"C:\Users\Nenyone Yay\Documents\GitHub\AppliedProgramming_SprintOne\filtered_data\!condensed_data"
def makeHistogram(path):

    years = [] ## A list of integers
    temperature = [] ## A list of lists
    avgTemperature = []

    with open(path, 'r') as file:
        csvreader = csv.reader(file)
        header = next(csvreader)

        for row in csvreader: ##Make a list of all the years that have data
            if len(row) != 0:
                if ((row[0] in years) == False):
                    years.append(row[0])
                    # print(row[0])        
        years.sort()
        for year in years:
            temperature.append([0])
    

    with open(path, 'r') as file:
        csvreader = csv.reader(file)
        header = next(csvreader)
        for row in csvreader:
            # print('hello')
            if len(row) != 0:
                # print("Hello")
                dataYear = years.index(row[0])
                # print(years.index(row[0]))
                temperature[dataYear].append(row[1])

    ##We have a list of lists, and it 'is' sorted by year.
    ##We want to end up with a new list, each one has the average of each list
    scanCount = 1
    for templist in temperature:
        if (scanCount % 100 == 0):
            print(scanCount)
        scanCount += 1
        result = 0
        for i in templist:
            result += float(i)
        avgTemperature.append(result/len(templist))

    print(avgTemperature)



    # print(years.index('1998'))
    # print(temperature[5])

    ## 

    plt.plot(years, avgTemperature, marker='o')
    plt.xlabel('Year')
    plt.ylabel('Temperature (Celcius)')
    plt.title('Average temperature per year')
    plt.show()
    return

makeHistogram(histogramDataPath)

