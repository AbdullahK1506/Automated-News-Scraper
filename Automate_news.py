# -*- coding: utf-8 -*-
"""
Created on Thu Feb 16 21:31:05 2023

@author: Abdullah
"""

# Firstly download necessary modules, libraries
# Download chromedriver in pc

# Creating driver. Driver allows to interact with website through selenium
from selenium import webdriver

from selenium.webdriver.chrome.options import Options

from selenium.webdriver.chrome.service import Service  # this extra import is needed in selenium 4 which wasn't required in selenium 3 

import pandas as pd                      
from datetime import datetime
import os  # this helps in interacting with the operating system  
import sys

application_path = os.path.dirname(sys.executable)  # getting the path of executable that is going to be created. path is attribute of os module, dirname is directory name
now = datetime.now()

month_day_year = now.strftime("%m%d%Y")  # this stands for string from time, getting time in string format in MMDDYY format

# Defining website and path we are using
website = "url"  
path = r"C:\Users\Abdullah\Downloads\chromedriver.exe"  # where chromedriver is downloaded

# Headless mode
options_ = Options()   # created object of options class
options_.headless = True

service_ = Service(executable_path = path)  

# Defining driver
driver = webdriver.Chrome(service = service_, options = options_) 
# service parameter is involved in starting and stopping the ChromeDriver service
# options has all the default parameters that sellenium works with

# Opening driver
driver.get(website)

titles_list = []
links_list = []

titles = driver.find_elements(by="xpath", value="//div/h2/a") # xpath is used to locate the element
links = driver.find_elements(by="xpath", value="//div/h2/a")  # driver.find_elements() returns a list

for title in titles:
    titles_list.append(title.text)
for link in links:
    links_list.append(link.get_attribute("href"))

# Now dataframe is to be created from these lists. Pandas library will be used for this purpose
my_dict = {"Title" : titles_list, "Link" : links_list} 
df_headlines = pd.DataFrame(my_dict)   # Data frame is created using dictionary

file_name = f"headline-{month_day_year}.csv"

final_path = os.path.join(application_path, file_name)  # csv would be sent to this path. This path is where executable is going to be located

# Exporting data frame to csv file
df_headlines.to_csv(final_path) # other options include json, excel, html etc

driver.quit()




