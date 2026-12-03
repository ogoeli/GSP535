#import the arcpy env
import arcpy
import fileinput 
import os
from final_functions import *
arcpy.env.overwriteOutput = True

#set the working directory to the final gdb
ws = r'C:\Users\ope4\OneDrive - Northern Arizona University\Desktop\ACADEMIC_SEMSTER\FALL 2026\GSP 535 - PROGRAMMING FOR GIS\WEEK15\Ignore\Final\FireDepartment.gdb'

arcpy.env.workspace = ws 

gdb = 'FireDepartment.gdb' #assign the GDB to a variable

BldgFootprints = 'BldgFootprints' #Identify the building footprint fc

# list all fire box features in the database 
#wild card - FireBoxMap_* finds all dataset that starts with FireBoxMap_
#the feature type is a 'Polygon'
#the feature_dataset is the GDB containing the fire boxes 0-43.
print('creating a feature dataset for the fire box ...')
fireBox_list = arcpy.ListFeatureClasses('FireBoxMap_*', 'Polygon') 
print(f'Fire box Data paths are {fireBox_list}')

#iterate over the fire box files
for box in fireBox_list:

#Check whether SFCount and MFCount exist   
    if FieldExists(box, 'SFCount'): #check if Field SFCount exists?
        print(f'Processing: {box}')
        
    else:
        arcpy.management.AddField(box, 'SFCount', "LONG") #If it does not exists, add a field with it
        
    if FieldExists(box, 'MFCount'): #check if field MFCount exists?
        print(f'Processing: {box}')
        
    else:
        arcpy.management.AddField(box, 'MFCount', "LONG")#If it does not exists, add a field with it
        
#Count single-family homes    

    bldgCountSF = CountBuildings(BldgFootprints, 1, box) #call CountBuildings() and store its returned value in bldgCount    

#Write the counts into the fire box for single-family homes
    WriteBuildingCount(box, 'SFCount', bldgCountSF)

    print(f'The {box} single-family building count is {bldgCountSF}') #check the output
    
#Count multifamily structures    

    bldgCountMF = CountBuildings(BldgFootprints, 2, box) #call CountBuildings() and store its returned value in bldgCount    

#Write the counts into the fire box for multifamily homes
    WriteBuildingCount(box, 'MFCount', bldgCountMF)

    print(f'The {box} multifamily building count is {bldgCountMF}') #check the output
        
sys.exit() # The script stops right here

