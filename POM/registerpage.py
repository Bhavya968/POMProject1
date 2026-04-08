from object_repository.register_locators import Register_Locators
reg=Register_Locators()
class Register_page:
   def __init__(self,driver):
       self.driver=driver
   def enter_name(self,name):
       self.driver.find_element(*reg.name).send_keys(name)
   def enter_email(self,email):
       self.driver.find_element(*reg.email).send_keys(email)
   def enter_pwd(self,pwdd):
       self.driver.find_element(*reg.pwd).send_keys(pwdd)
   def click_reg(self):
       self.driver.find_element(*reg.reg_btn).click()
