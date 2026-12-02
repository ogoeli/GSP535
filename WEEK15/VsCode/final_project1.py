#import the arcpy env
import arcpy
import fileinput 
import os
arcpy.env.overwriteOutput = True

#set the working directory to the EX09
ws = r'C:\Users\ope4\OneDrive - Northern Arizona University\Desktop\ACADEMIC_SEMSTER\FALL 2026\GSP 535 - PROGRAMMING FOR GIS\WEEK13\Ignore\PythonScripting_Ex09_Data\Ex09'

arcpy.env.workspace = ws 
