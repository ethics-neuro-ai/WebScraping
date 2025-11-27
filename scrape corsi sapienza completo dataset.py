from selenium import webdriver
from bs4 import BeautifulSoup
import pandas as pd
from webdriver_manager.chrome import ChromeDriverManager

driver = webdriver.Chrome(ChromeDriverManager().install())


names=[] #List to store name of the course
faculties=[] #List to store price of the webpage
typeofcourses=[] #List to store rating of the product
languages=[]#list to store idioms
websites=[] #list to store website of each course
obiettivi=[]#list to store obiettivi formativi
corsi=[]#list of description of each course
percorsi=[]#list of exams
descrizionepr=[]#list of descrizione perc
requisiti=[]#list req iscrizione
driver.get(' https://corsidilaurea.uniroma1.it/it/solr-offerta-formativa-t?search_api_views_fulltext=&page=1')

content = driver.page_source
soup = BeautifulSoup(content)
for t in soup.findAll('tr', attrs={'class':['even','odd','odd views-row-first','even views-row-last','odd views-row-last','even views-row-first'] }) :
    name=t.find('td', attrs={'class':'views-field views-field-title-field'})
    faculty=t.find('td', attrs={'class':'views-field views-field-field-facolta'})
    typeofcourse=t.find('td', attrs={'class':'views-field views-field-field-tipologia-corso'})
    for i in t.findAll('img'):
        language=i['title']
    a=t.find('a', href=True, text=True)
    if a!= None:
        website=a['href']#prova a mettere a=t.find('a', href=True, text=True)togli il for
    driver.get(website)
    content_ = driver.page_source
    soup_ = BeautifulSoup(content_)
    
    w = soup_.find('div',attrs={'class':'window-header-green cdl-home-block same-height clearfix'}) # cerca nelo sito del corso il sito degli obt
    sito=w['data-block-uri']
    #obiettivi.append(sito)
    driver.get(sito)
    content1 = driver.page_source
    soup1 = BeautifulSoup(content1)
    completetext=" "
    for ob in soup1.findAll('div',attrs={'class':'field-item even'}): #cerca nel sito degli obiettivi
        #devo prendere i p
        #completetext=" "
        #obiettivo=ob.find('p').getText
            
            
        obiettivo=None
        if ob.find('p') != None:
            obiettivo=ob.find('p')
        
            completetext+=str(obiettivo)
    if completetext not in obiettivi:
        obiettivi.append(completetext)

    c = soup_.find('div',attrs={'id':'id-corso'}) # cerca nelo sito del corso il sito degli obt
    sito=c['data-block-uri']
    #obiettivi.append(sito)
    driver.get(sito)
    content1 = driver.page_source
    soup1 = BeautifulSoup(content1)
    completeco=" "
    for co in soup1.findAll('div',attrs={'class':'field-item even'}): #cerca nel sito degli obiettivi
        
        corso=None
        if co.find('p') != None:
            corso=co.find('p')
        
            completeco+=str(corso)
    if completeco not in corsi:
        corsi.append(completeco)
    
            
         #chiudo l ultima pagina aperta ->pagina degli obiettivi formativi sono nel for del corso
    
    p = soup_.find('div',attrs={'class':'window-header-blue cdl-home-block same-height clearfix'}) # cerca nelo sito del corso il sito degli obt
    sito=p['data-block-uri'] #apre pagina percorso formativo
    #obiettivi.append(sito)
    driver.get(sito)
    content1 = driver.page_source
    soup1 = BeautifulSoup(content1)
    completepe=" "
    for pe in soup1.findAll('td',attrs={'class':'open-insegnamento-detail insegnamento-title'}): #cerca nel sito delpercorso
        
        percorso=None
        if pe != None:
            percorso=pe.text
            #bootstrap-fieldgroup-nav-item--descrizione-del-percorso-di-formazione <p>
            #field field-name-field-descrizione-del-percorso-d field-type-text-long field-label-hidden
            completepe+=str(percorso)
    if completepe not in percorsi:
        percorsi.append(completepe)
    desper=soup1.find('div',attrs={'class':'field field-name-field-descrizione-del-percorso-d field-type-text-long field-label-hidden'})
    descrizionepr.append(desper.text)


    r = soup_.find('div',attrs={'class':'window-header-red cdl-home-block same-height clearfix','id':False}) # cerca nelo sito del corso il sito degli obt
    sito=r['data-block-uri'] #apre pagina???
    #requisiti.append(sito)
    driver.get(sito)
    content1 = driver.page_source
    soup1 = BeautifulSoup(content1)
    completere=" "
    for req in soup1.findAll('div',attrs={'class':'tab-content group-nav field-group-bootstrap_fieldgroup_nav'}): #cerca nel sito delpercorso
        
        requisito=None
        if req != None:
            for requisito in req.findAll('div',attrs={'class':'field-item even'}) :
            #bootstrap-fieldgroup-nav-item--descrizione-del-percorso-di-formazione <p>
            #field field-name-field-descrizione-del-percorso-d field-type-text-long field-label-hidden
                completere+=str(requisito.text)
    if completere not in requisiti:
        requisiti.append(completere)
    

    
         
            
    #da=pd.DataFrame({"requisiti iscrizione":requisiti})
    #da.to_csv('daticorso.csv', index=False, encoding='utf-8')

        
    #se scrivo qua sono fuori dal for del corso e sono nel catalogo studi
    #obiettivi=[]

    names.append(name.text)
    faculties.append(faculty.text)
    typeofcourses.append(typeofcourse.text)
    languages.append(language) 
    websites.append(website)
    #obiettivi.append(completetext)

    df = pd.DataFrame({'Name':names,'Faculty':faculties,"Tipe of course":typeofcourses,"Language":languages,"Website":websites,"Obiettivi Formativi":obiettivi, "Descrizione corso": corsi ,"Percorso formativo":percorsi,"Descrizione percorso formativo":descrizionepr,"Requisiti e Iscrizione":requisiti}) 
    df.to_csv('sapienzacorsi.csv', index=False, encoding='utf-8')
driver.close