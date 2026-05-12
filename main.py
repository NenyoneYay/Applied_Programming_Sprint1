import tarfile
import os
import csv
import shutil
import matplotlib.pyplot as plt

###https://www.ncei.noaa.gov/data/###

##Check if the dump path already has files in it
filedump_path = r"gsoy_data"
folderEmpty = True
for _ in os.scandir(filedump_path): 
    folderEmpty = False
    break


###Function: Extract the tar file (warning: This will extract over 80,000 csv files, and will take a while)
def releaseTheFiles():
    with tarfile.open("data/gsoy-latest.tar.gz") as tar: ###Yknow, for if we wanted all 80,000 files to read through. For, some reason.
        tar.extractall("gsoy_data")


###Funtion: Filter the data by country gathered in
def filterByCountry(): ##Delete all files that do not have the string in their name
    for file in os.scandir(filedump_path):
        if "US" in file.name:
            pass
        else:
            os.remove(file)



###Function###
###Purpose: Filter the files to only include files with the specified statistic
###Parameters: string: path, string: filtered term
def makeFilteredFolder(path, term, foldername):
    i = 0
    for file in os.scandir(path):
        i += 1
        if i % 100 == 0:
        
            print(f"Scanning: {i} / 37,416")
        with open(file.path, 'r') as csvfile:
            csvreader = csv.reader(csvfile) ##Create a reader object
            fields = next(csvreader) ##Read header

            if term in fields:
                shutil.copy(file.path, foldername)
            else:
                pass



###Function: Put the data into a list
###Parameters: folder to grab data from, parameter to put into a list, then output that list into a single csv
def putDataInList(path, statistic, output):
    outputFields = ['Year', statistic]
    listOfStats = []
    i = 1
    for file in os.scandir(path): ##Open each file in the folder
        with open(file.path, 'r') as csvfile:
            csvreader = csv.reader(csvfile)
            fields = next(csvreader) ##Store the header info
            fieldsIndex = fields.index(statistic) ##Find the desired statistic's index
            fieldsYearIndex = fields.index("DATE")
            for row in csvreader:
                if row[fieldsIndex] != "":
                    listOfStats.append([row[fieldsYearIndex], row[fieldsIndex]]) ##Add the statistic's 

        i += 1
        if i % 100 == 0:
            print(f"Listing: {i} ")

    # print(len(listOfStats))

    with open(output, 'w') as outputFile:
        csvwriter = csv.writer(outputFile)
        csvwriter.writerow(outputFields)
        csvwriter.writerows(listOfStats)

###Function: Make a graph of the data
###Parameters: Path to the folder with the data in it (string path), name of the statistic to be on the Y axis (string), name of the graph (string)
def makeHistogram(path, statName, graphTitle):

    years = [] ## A list of integers
    statistic = [] ## A list of lists
    avgStatistic = []
    listLengths = []

    with open(path, 'r') as file:
        csvreader = csv.reader(file)
        header = next(csvreader)

        for row in csvreader: ##Make a list of all the years that have data
            if len(row) != 0:
                if ((float(row[0]) >= 1900) and ((row[0] in years) == False)):
                    years.append(row[0])
                    # print(row[0])        
        years.sort()
        for year in years:
            statistic.append([0])
    

    with open(path, 'r') as file:
        csvreader = csv.reader(file)
        header = next(csvreader)
        for row in csvreader:
            # print('hello')
            if len(row) != 0:
                # print("Hello")
                if float(row[0]) >= 1900:
                    dataYear = years.index(row[0])
                    # print(years.index(row[0]))
                    statistic[dataYear].append(row[1])

    ##We have a list of lists, and it 'is' sorted by year.
    ##We want to end up with a new list, each one has the average of each list
    scanCount = 1
    for statlist in statistic:
        if (scanCount % 100 == 0):
            print(scanCount)
        scanCount += 1
        result = 0
        for i in statlist:
            result += float(i)
        avgStatistic.append(result/len(statlist))


    ##Problem: For earlier years, there isn't really enough data. Let's get rid of every year with fewer than 50 datapoints.

    plt.plot(years, avgStatistic, marker='o')
    plt.xlabel('Year')
    plt.ylabel(statName)
    plt.title(graphTitle)
    plt.show()
    return

# makeHistogram(histogramDataPath, 'Temperature', "Average Temperature by Year")

# makeFilteredFolder(filedump_path, "TAVG", "average-annual-temps")

# path = r"averate-annual-temps"
# outputPath = r"filtered_data\!condensed_data"
# putDataInList(path, "TAVG", outputPath)

if (folderEmpty):
    releaseTheFiles()
    filterByCountry()
    makeFilteredFolder(filedump_path, "TAVG", "average-annual-temps")

putDataInList(r"work-folder", "TAVG", r"filtered_data\condensed-data.csv")
makeHistogram(r"filtered_data\condensed-data.csv", 'Temperature', 'Average Temperature by Year')

putDataInList(r"work-folder", "PRCP", r"filtered_data\precipitation-data.csv")
makeHistogram(r"filtered_data\precipitation-data.csv", "Precipitation", "Total annual precipitation")