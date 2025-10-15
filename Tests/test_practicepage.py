import pytest
from selenium import webdriver
from Pages.Practicepage import PracticePage
from Tests.test_basetest import BaseTest
from Config import config


class Test_practicepage(BaseTest):

    
    def setup_method(self):
        self.practice_page = PracticePage(self.driver)


    



        