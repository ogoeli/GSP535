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

#collect user input
fireBoxNum = input('Enter fire box number:')

#collect user building code
bldgCode = input('Enter building code:')
    
#Validate user inputs
userInput = ValidateInputs(fireBoxNum, bldgCode) #collect user input

if userInput == True:
    
    fireBoxNum = int(fireBoxNum) #convert user inputs to integer
    bldgCode = int(bldgCode) #convert user inputs to integer

#Generate the fire box feature class name
    print('creating a feature dataset for the fire box ...')
    print(f'Fire box name is FireBoxMap_{fireBoxNum}') #print the user fire box num entry

    fireBoxName = f'FireBoxMap_{fireBoxNum}' #store the resulting name in a variable.
    
#Determine the output field name
    fieldName = GetFieldName(bldgCode) #get the bulding code using the GetFieldName function using the user's building code.
    print(f'The building code is {fieldName}') #print ouput

#Check whether the field exists 
    if FieldExists(fireBoxName, fieldName): #check if Field SFCount exists?
        print(f'Processing: {fireBoxName}')
        
    else:
        arcpy.management.AddField(fireBoxName, fieldName, "LONG") #If it does not exists, add a field with it

#Count homes    

    bldgCount = CountBuildings(BldgFootprints, bldgCode, fireBoxName) #call CountBuildings() and store its returned value in bldgCount    

#Write the counts into the fire box for the homes
    WriteBuildingCount(fireBoxName, fieldName, bldgCount)

    print(f'The {fireBoxName} building count is {bldgCount}') #check the output
        
#Display the result
    bldgType = GetBuildingType(bldgCode)
    print(f'the building type is {bldgType}')


else:
    print('Enter a valid fire box number and valid building code')
