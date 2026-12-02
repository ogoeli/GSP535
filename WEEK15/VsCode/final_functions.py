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
        if field.name == fieldname:
            return True #print statement
    else:
        return False

#use the function
x = FieldExists('BldgFootprints', 'UseCode')
print(x)


#function to count buildings
def CountBuildings(bldgfc, bldgcode, boxfc):    
    # Make a layer from the feature class
    sqlExp = f"UseCode = {bldgcode}"
    newfc =  arcpy.management.MakeFeatureLayer(bldgfc, "FireBuildingsLyr", sqlExp)
    # select parcels that intersect the well path buffer
    parcels_selected = arcpy.management.SelectLayerByLocation(newfc, 'HAVE_THEIR_CENTER_IN', boxfc)
    result = arcpy.management.GetCount(parcels_selected)
    count = int(result[0])
    return count

#use the function
a = CountBuildings('BldgFootprints', 1, 'FireBoxMap_0')
print(a)

#write the fucntion to write building count
def WriteBuildingCount(fcname, fieldname, count):
    with arcpy.da.UpdateCursor(fcname, fieldname) as cursor:
        for row in cursor:
            row[0] = count
            cursor.updateRow(row)
#use the function
b = WriteBuildingCount('FireBoxMap_0', 'MFCount', a) #a is result from the count building function
print(b)

# function must check the following and return a Boolean value True or False:
def ValidateInputs(boxnumber, buildingcode):
    if not isinstance(boxnumber, int):
        return False    
    if not (0 <= boxnumber <= 43):
            return False
    if not isinstance(buildingcode, int):
        return False    
    if not (1 <= buildingcode <= 8):
            return False
    if arcpy.Exists(f'FireBoxMap_{boxnumber}'):
        return True
    else:
        return False

    

