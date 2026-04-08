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
# (.venv) PS C:\Users\admin\PycharmProjects\PythonProject\Page_Object_Model_E23\Scripts> pytest test_demoqspi.py -vs
# =============================================================== test session starts ===============================================================
# platform win32 -- Python 3.12.10, pytest-9.0.2, pluggy-1.6.0 -- C:\Users\admin\PycharmProjects\PythonProject\Page_Object_Model_E23\.venv\Scripts\python.exe
# cachedir: .pytest_cache
# rootdir: C:\Users\admin\PycharmProjects\PythonProject\Page_Object_Model_E23\Scripts
# collected 1 item
#
# test_demoqspi.py::test_case PASSED