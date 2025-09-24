import csv
import time
from datetime import datetime
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Firefox()
driver.maximize_window()
driver.get("https://voters.eci.gov.in/login")

with open("NOTDONE.csv", "a", newline="") as csvfile:
    csv_writer = csv.writer(csvfile)
    csv_writer.writerow(["SNo", "Reference Number"])

with open("OUTPUT_APPREFNO.csv", "a", newline="") as csvfile:
    csv_writer = csv.writer(csvfile)
    csv_writer.writerow(["SNo", "Reference Number", "State", "AC", "First Name", "Last Name", "Form Type", "Submission Date", "Current Status", "Reason" "Login Status"])

Mob_Epicno_input_box = driver.find_element(By.NAME, "mobOrEpic").send_keys("7780713642")
password_input_box = driver.find_element(By.NAME, "password").send_keys("Superman@123")
time.sleep(40)

driver.get("https://voters.eci.gov.in/home/track")

with open('USERENTRIS_EC_VALID_0.csv', 'r') as csv_file:
    csv_reader = csv.DictReader(csv_file)
    Sno = 1  

    for column in csv_reader:
        APPREFNO = column['APPREFNO'].strip()
        try:
            WebDriverWait(driver, 5).until(EC.visibility_of_element_located((By.NAME, "refNo")))
            driver.find_element(By.NAME, "refNo").clear()
            WebDriverWait(driver, 5).until(EC.visibility_of_element_located((By.NAME, "refNo")))
            driver.find_element(By.NAME, "refNo").send_keys(APPREFNO)
            WebDriverWait(driver, 5).until(EC.visibility_of_element_located((By.NAME, "refNo")))
            
            # Wait for the state dropdown to be visible
            WebDriverWait(driver, 1).until(EC.visibility_of_element_located((By.NAME, "state")))
            Select(driver.find_element(By.NAME, "state")).select_by_value("S01")

            # Wait for the login button to be clickable
            driver.find_element(By.XPATH,'/html/body/div/div/div/div[3]/div/div[2]/div/div/div[4]/div/button').click()
            WebDriverWait(driver, 5).until(EC.element_to_be_clickable((By.XPATH, '/html/body/div/div/div/div[3]/div/div[2]/div/div/div[4]/div/button')))
    
            # Wait for the table to be visible
            AppRefnoVal = driver.find_element(By.XPATH, '/html/body/div/div/div/div[3]/div/div[2]/div/div/div[5]/table/tbody/tr/td[2]').text
            StatenameVal = driver.find_element(By.XPATH, '/html/body/div/div/div/div[3]/div/div[2]/div/div/div[5]/table/tbody/tr/td[3]').text
            AcVal = driver.find_element(By.XPATH, '/html/body/div/div/div/div[3]/div/div[2]/div/div/div[5]/table/tbody/tr/td[4]').text
            FnameVal = driver.find_element(By.XPATH, '/html/body/div/div/div/div[3]/div/div[2]/div/div/div[5]/table/tbody/tr/td[5]').text
            LnameVal = driver.find_element(By.XPATH, '/html/body/div/div/div/div[3]/div/div[2]/div/div/div[5]/table/tbody/tr/td[6]').text
            FormtypeVal = driver.find_element(By.XPATH, '/html/body/div/div/div/div[3]/div/div[2]/div/div/div[5]/table/tbody/tr/td[7]').text
            SubmissiondateVal = driver.find_element(By.XPATH, '/html/body/div/div/div/div[3]/div/div[2]/div/div/div[5]/table/tbody/tr/td[8]').text
            CurrentstatusVal = driver.find_element(By.XPATH, '/html/body/div/div/div/div[3]/div/div[2]/div/div/div[5]/table/tbody/tr/td[9]').text
            # WebDriverWait(driver, 3).until(EC.visibility_of_element_located((By.XPATH, '/html/body/div/div/div/div[3]/div/div[2]/div/div/div[5]/table/tbody/tr/td[2]')))

            try:
                submitval = driver.find_element(By.XPATH, '/html/body/div/div/div/div[3]/div/div[2]/div/div/div[5]/table/tbody/tr[2]/td/div/div/div/div[1]/h4')
            except:
                dropdown_btn = driver.find_element(By.XPATH, '/html/body/div/div/div/div[3]/div/div[2]/div/div/div[5]/table/tbody/tr/td[10]/b/i')
                WebDriverWait(driver, 2).until(EC.element_to_be_clickable((By.XPATH, '/html/body/div/div/div/div[3]/div/div[2]/div/div/div[5]/table/tbody/tr/td[10]/b/i')))
                dropdown_btn.click()

            ec_submitted_val = 0
            ec_submitted_dt = ''
            ec_bloassigned_val = 0
            ec_bloassigned_dt = ''
            ec_fieldverified_val = 0
            ec_fieldverified_dt = ''
            ec_accepted_rejected_val = 0
            ec_accepted_rejected_dt = ''
            ec_accepted_rejected_reason =''
            ec_epic = 0
            ec_epic_val = ''
            try:
                submitval = driver.find_element(By.XPATH, '/html/body/div/div/div/div[3]/div/div[2]/div/div/div[5]/table/tbody/tr[2]/td/div/div/div/div[1]/h4').text

                str_submitted = submitval.split("\n")
                ec_submitted_val = 1 #str_submitted[0]
                ec_submitted_dt = str_submitted[1].replace("T", " ")
            except Exception:
                Submitted = ''

            try:
                Bloassignedval = driver.find_element(By.XPATH, '/html/body/div/div/div/div[3]/div/div[2]/div/div/div[5]/table/tbody/tr[2]/td/div/div/div/div[2]/h4').text

                str_bloassigned = Bloassignedval.split("\n")

                if (str_bloassigned[0] == "Rejected"):
                    ec_accepted_rejected_val = 2   

                    ec_accepted_rejected_dt = str_bloassigned[1].replace("T", " ")

                    if (ec_accepted_rejected_val == 2):
                        ec_accepted_rejected_reason = str_bloassigned[2].replace("Reason: ", "").replace("'","")
                    else:
                        ec_accepted_rejected_reason = ''
                else:                    
                    ec_bloassigned_val = 1 #str_bloassigned[0]
                    ec_bloassigned_dt = str_bloassigned[1].replace("T", " ")
            except Exception:
                Bloassignedval= ''

            try:
                Field_Verifiedval = driver.find_element(By.XPATH, '/html/body/div/div/div/div[3]/div/div[2]/div/div/div[5]/table/tbody/tr[2]/td/div/div/div/div[3]/h4').text

                str_fieldverified = Field_Verifiedval.split("\n")
                ec_fieldverified_val = 1 #str_fieldverified[0]
                ec_fieldverified_dt = str_fieldverified[1].replace("T", " ")

            except Exception:
                Field_Verifiedval = ''

            try:
                Accept_rejectval = driver.find_element(By.XPATH, '/html/body/div/div/div/div[3]/div/div[2]/div/div/div[5]/table/tbody/tr[2]/td/div/div/div/div[4]/h4').text

                str_accepted_rejected = Accept_rejectval.split("\n")

                if (str_accepted_rejected[0] == "Accepted"):
                    ec_accepted_rejected_val = 1
                elif (str_accepted_rejected[0] == "Rejected"):
                    ec_accepted_rejected_val = 2   
                else:
                    ec_accepted_rejected_val = 0   

                ec_accepted_rejected_dt = str_accepted_rejected[1].replace("T", " ")

                if (ec_accepted_rejected_val == 2):
                    ec_accepted_rejected_reason = str_accepted_rejected[2].replace("Reason: ", "").replace("'","")
                else:
                    ec_accepted_rejected_reason = ''    
            except Exception:
                Accept_rejectval = ''

            try:
                EPICGeneratedval = driver.find_element(By.XPATH, '/html/body/div/div/div/div[3]/div/div[2]/div/div/div[5]/table/tbody/tr[2]/td/div/div/div/div[5]/h4').text

                str_epic_val = EPICGeneratedval.split("\n")
                ec_epic = 1 #str_epic_val[0]
                ec_epic_val = str_epic_val[1]

                if (ec_epic == 1):
                    val_process_status = 9
                else:
                    val_process_status = 1
            except Exception:
                EPICGeneratedval = ''
                val_process_status = 1
            
            with open("OUTPUT_APPREFNO.csv", "a", newline="") as csvfile:
                csv_writer = csv.writer(csvfile)
                csv_writer.writerow([Sno, AppRefnoVal, StatenameVal, AcVal, FnameVal, LnameVal, FormtypeVal, SubmissiondateVal, CurrentstatusVal, ec_accepted_rejected_reason, "Valid"])
            Sno += 1
        except Exception:
            with open("NOTDONE.csv", "a", newline="") as csvfile:
                csv_writer = csv.writer(csvfile)
                csv_writer.writerow([APPREFNO])
            Sno += 1
driver.quit()
