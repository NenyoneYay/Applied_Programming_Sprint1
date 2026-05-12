# Data Analysis: NCEI Global Environment Data Analysis

In this project, we extract data from the NCEI's Global Summary of the Year data dump (over 80,000 files to sift through!) and parse it into readable graphs.

## Instructions for Build and Use

Steps to build and/or run the software:

1. Install Python and an environment to run it in (Visual Studio Code)
2. Clone the repository
3. Ensure libraries are installed, using pip to install any libraries missing
4. Visit https://www.ncei.noaa.gov/data/global-summary-of-the-year/archive/ and install gsoy-latest.tar.gz into "data" folder
Libraries needed: os, tarfile, csv, shutil, matplotlib.pyplot


Instructions for using the software:

1. Ensure you have downloaded gsoy-latest.tar.gz into "data" folder from https://www.ncei.noaa.gov/data/global-summary-of-the-year/archive/
1. Run main
WARNING: This code will extract a .tar file, resulting in over 80,000 csv files for data reading. Do not run unless you are ok with having 80,000 csv files added to your storage.
2. If desired, you can copy/paste the two function calls at the end of the main file to parse additional data. Read the datainfo.txt file in the data folder to find descriptions of the data and the letter code needed to search it. 

## Development Environment

To recreate the development environment, you need the following software and/or libraries with the specified versions:

* Python 3.12.0
* Libraries: os, tarfile, csv, shutil, matplotlib.pyplot
* An IDE to run Python (such as Visual Studio Code)

## Useful Websites to Learn More

I found these websites useful in developing this software:

* https://www.w3schools.com/Links to an external site.
* https://www.ncei.noaa.gov

## Future Work

The following items I plan to fix, improve, and/or add to this project in the future:

* [ ] Better ui: I would love to create a "main" function that uses text prompts and inputs to better guide the user in what data they want to find
* [ ] More chart types: Currently a line graph is the only type of graph that can be created: Histograms, bar charts, etc would be a helpful addition.
* [ ] Find out how to accomplish this code without extracting 80,000 csv files. Like seriously.
