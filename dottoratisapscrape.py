from selenium import webdriver
from bs4 import BeautifulSoup
import pandas as pd
from webdriver_manager.chrome import ChromeDriverManager
import re

driver = webdriver.Chrome(ChromeDriverManager().install())

scuole=[] #List to store name of the school to which the phd belongs
nomi=[] #List to store price of the name
websites=[] #List to store price of the webpage
obiettivi=[] #list of obj
truesite=[]#list of site
presentazioni=[]
concorsi=[]


driver.get('https://www.uniroma1.it/it/pagina/elenco-dei-corsi-di-dottorato')

content = driver.page_source
soup = BeautifulSoup(content)

for s in soup.findAll('div', attrs={'class':'table-responsive'}):
    for sc in s.findAll('tr',attrs={'class':['odd views-row-first','views-field views-field-title-field-et','even','odd','even views-row-last','odd views-row-last']}):
        nome=sc.find('td',attrs={'class':'views-field views-field-title-field-et'}).text
        nomi.append(nome)
        scuola=sc.find('td',attrs={'class':'views-field views-field-field-scuola'}).text
        scuole.append(scuola)
        a=sc.find('a', href=True, text=True)
        website='https://www.uniroma1.it'
        if a!= None:
            website+=a['href']#prova a mettere a=t.find('a', href=True, text=True)togli il for
        
        websites.append(website)
        driver.get(website)
        content_ = driver.page_source
        soup_ = BeautifulSoup(content_)
        o=soup_.find('div',attrs={'id':'ui-accordion-jquery-ui-filter-panel-0'})
        ob=None
        if o!= None :
            if o.find('p') !=None:
                ob=o.find('p').text
        obiettivi.append(ob)
        w=soup_.find('div',attrs={'class':'field field-name-field-collegamenti-esterni field-type-link-field field-label-above'})
        a=w.find('a', href=True, text=True)
        if a!=None:    
            truew=a['href']
        truesite.append(truew)

        driver.get(truew)
        content_ = driver.page_source
        soup_ = BeautifulSoup(content_)
        p = soup_.find('div',attrs={'class','field-item even'})
        pres=None
        if p!=None:
            pres=p.find('div').text
        presentazioni.append(pres)
        url='https://phd.uniroma1.it/web/' 
        a= soup_.find('a',text=re.compile('Concorso di ammissione 35° ciclo'))
        if a!=None:
            url+=a['href']
        driver.get(url)
        content_ = driver.page_source
        soup_ = BeautifulSoup(content_)
        rule= soup_.find('div',attrs={'class':'field-item even'}).text
        ruletext=" "
        
        '''i =rule.find('td',attrs={'valign':False})
        if i!=None:
            ruletext=i.text'''
        concorsi.append(rule)
        



        df=pd.DataFrame({"Denomination":nomi,"Website":websites,"School belong":scuole,"obiettivi":obiettivi,'Complete website':truesite,'Descrizione':presentazioni,"Rules" : concorsi})
        df.to_csv('sapienzadottorati21.csv', index=False, encoding='utf-8')
driver.close