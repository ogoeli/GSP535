#import the arcpy env
import arcpy
import fileinput 
import os
arcpy.env.overwriteOutput = True

#set the working directory to the final gdb
ws = r'C:\Users\ope4\OneDrive - Northern Arizona University\Desktop\ACADEMIC_SEMSTER\FALL 2026\GSP 535 - PROGRAMMING FOR GIS\WEEK15\Ignore\Final\FireDepartment.gdb'

arcpy.env.workspace = ws 


#function to check if the field exists
def FieldExists(fcname, fieldname):
    fieldlist = arcpy.ListFields(fcname) # call ListFields() returns a list of Field objects from the fcname shapefile
    for field in fieldlist: #start of the for loop
        if field.name == fieldname: #iterate over the field names
            return True #print statement
    else:
        return False

#use the FieldExists function
#x = FieldExists('BldgFootprints', 'UseCode')
#print(x)


#function to count buildings
def CountBuildings(bldgfc, bldgcode, boxfc):    
    # Make a layer from the feature class
    sqlExp = f"UseCode = {bldgcode}" #sql experssion to check the building code
    newfc =  arcpy.management.MakeFeatureLayer(bldgfc, f"FireBuildingsLyr_{bldgcode}", sqlExp) #make a layer using the building code
    # select fc that have center in 
    parcels_selected = arcpy.management.SelectLayerByLocation(newfc, 'HAVE_THEIR_CENTER_IN', boxfc)
    result = arcpy.management.GetCount(parcels_selected) #get the count of fc
    count = int(result[0])
    return count

#use the CountBuildings function
#a = CountBuildings('BldgFootprints', 1, 'FireBoxMap_0')
#print(a)

#write the fucntion to write building count
def WriteBuildingCount(fcname, fieldname, count):
    with arcpy.da.UpdateCursor(fcname, fieldname) as cursor: #use of an update cursor to update an existing field's value.
        for row in cursor: #for each row in the fc
            row[0] = count #assign it the value of the CountBuildings()
            cursor.updateRow(row) #update the fc with the count dervied into the created field
#use the WriteBuildingCount function
#b = WriteBuildingCount('FireBoxMap_0', 'MFCount', a) #a is result from the count building function
#print(b)

# ValidateInputs function which must check the following and return a Boolean value True or False:
def ValidateInputs(boxnumber, buildingcode):
# Convert inputs to integers
    try:
        boxnumber = int(boxnumber)
        buildingcode = int(buildingcode)
#if not, value error
    except ValueError:
        return False
# Check that fire box number is between 0 and 43
    if not isinstance(boxnumber, int):
        return False    
    if not (0 <= boxnumber <= 43):
            return False
    if not isinstance(buildingcode, int):
        return False
# Check that building code is between 1 and 8
    if not (1 <= buildingcode <= 8):
            return False
# Check whether the fire box feature class exists
    if arcpy.Exists(f'FireBoxMap_{boxnumber}'):
        return True
    else:
        return False

#function to get field name
def GetFieldName(buildingcode):
    bldinput = {1: 'SFCount',
               2: 'MFCount',
               3: 'ComCount',
               4: 'IndCount',
               5: 'CityCount',
               6: 'ShedCount',
               7: 'SchCount',
               8: 'ChurCount'}
    return bldinput[buildingcode]

#function to get building type
def GetBuildingType(buildingcode):
    bldinput = {1: 'Single family',
               2: 'Multi-family',
               3: 'Commercial',
               4: 'Industrial',
               5: 'City Property',
               6: 'Storage Sheds',
               7: 'Schools',
               8: 'Church'}
    return bldinput[buildingcode]
