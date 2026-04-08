from POM.registerpage import Register_page
from generic_utilities.demoqspi import read_excel
from time import sleep
name,email,pwd=read_excel()
def test_case(setup):
   reg_page = Register_page(setup)
   reg_page.enter_name(name)
   sleep(2)
   reg_page.enter_email(email)
   sleep(2)
   reg_page.enter_pwd(pwd)
   sleep(2)
   reg_page.click_reg()
   sleep(2)
