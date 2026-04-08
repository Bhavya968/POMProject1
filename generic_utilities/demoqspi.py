from xlrd import *
def read_excel():
   wb=open_workbook("C:\\Users\\admin\\PycharmProjects\\PythonProject\\Page_Object_Model_E23\\generic_utilities\\demoqspi_data.xlsx")
   sheet=wb.sheet_by_name("Sheet1")
   row=sheet.row_values(1)              #['arbin','arbin@gmail.com',12345]
   name=row[0]
   email=row[1]
   pwd=row[2]
   return name,email,pwd
