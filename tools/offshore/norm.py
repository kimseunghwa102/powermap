import re
NM={'US':'us','USA':'us','United States':'us','India':'in','IN':'in','Spain':'es','ES':'es','Russia':'ru','RU':'ru','RU/SU':'ru','UK':'gb','GB':'gb','United Kingdom':'gb',
'Canada':'ca','CA':'ca','Italy':'it','IT':'it','ITA':'it','IT/BR':'br','Mexico':'mx','MX':'mx','France':'fr','FR':'fr','Germany':'de','DE':'de','Colombia':'co','Pakistan':'pk','PK':'pk','PAK':'pk',
'Argentina':'ar','AR':'ar','ARG':'ar','Greece':'gr','GR':'gr','Malaysia':'my','MY':'my','Uruguay':'uy','UY':'uy','Uruguay ':'uy','Australia':'au','AU':'au','AUS':'au','IL':'il','Israel':'il','Brazil':'br','BR':'br',
'Lebanon':'lb','LB':'lb','ZA':'za','Hong Kong':'hk','Indonesia':'id','Panama':'pa','PA':'pa','Sweden':'se','SE':'se','Serbia':'rs','Nigeria':'ng','NG':'ng','Ukraine':'ua','UKR':'ua','Philippines':'ph','PH':'ph',
'NL':'nl','Netherlands':'nl','Switzerland':'ch','Dominican Republic':'do','DOM':'do','Japan':'jp','Kazakhstan':'kz','El Salvador':'sv','Honduras':'hn','Morocco':'ma','MA':'ma','QAT':'qa','Qatar':'qa',
'ISL':'is','IS':'is','EC':'ec','Ecuador':'ec','MT':'mt','Malta':'mt','SA':'sa','SAU':'sa','Saudi Arabia':'sa','VE':'ve','Venezuela':'ve','CN':'cn','China':'cn','CN/MO':'cn','GH':'gh','Ghana':'gh','Paraguay':'py',
'Ireland':'ie','IRL':'ie','IE':'ie','Turkey':'tr','Denmark':'dk','Chile':'cl','Romania':'ro','Taiwan':'tw','Kenya':'ke','KE/IN':'ke','Jordan':'jo','JO':'jo','Mongolia':'mn','UAE':'ae','United Arab Emirates':'ae',
'SUD':'sd','Georgia (country)':'ge','MDA':'md','IRQ':'iq','DZ':'dz','AD':'ad','AO':'ao','BW':'bw','KH':'kh','CD':'cd','Democratic Republic of the Congo':'cd','CG':'cg','Republic of the Congo':'cg',
'GB/IS/IL':'is','PS':'ps','PL':'pl','ZM':'zm','Zambia':'zm','AZ/SU':'az','Azerbaijan':'az','EG':'eg','GN':'gn','MG':'mg','CY/SY':'sy','Puerto Rico':'pr','CY/IL':'il','RU/IL/SU':'il','FR/IL':'il',
'FR/MA':'ma','SA/PS':'sa','BE':'be','Costa Rica':'cr','Liberia':'lr','Austria':'at','EU':'lt','US/GB':'gb','PL/BR/CO/BO':'br','CH/ZA/AU':'ch','CH/AO':'ch','ES/US/BE/IL':'ch','HU/US':'us',
'Bermuda':'bm','Isle of Man':'im','Singapore':'sg','Cyprus':'cy','Peru':'pe','Ivory Coast':'ci','CZE':'cz','Bahrain':'bh','Haiti':'ht','Mozambique':'mz','Uganda':'ug','Sri Lanka':'lk','Tunisia':'tn',
'Chad':'bg','Belize':'bz','Nepal':'np','Montenegro':'me','Zimbabwe':'zw','South Korea':'kr','KR':'kr','Monaco':'mc','GA':'ga'}
NM.update({'CZE':'cz','Czech Republic':'cz','Peru':'pe','Norway':'no','Denmark':'dk','Finland':'fi','Ireland':'ie','IE':'ie','Belgium':'be','BE':'be','Austria':'at','Poland':'pl','PL':'pl','Portugal':'pt','Hungary':'hu','Romania':'ro','Cambodia':'kh','Costa Rica':'cr'})
# 국적 표시가 빈 줄: 이름·설명으로 정함
BL={'Darío Loperfido':'ar','Newton Cardoso Jr':'br','Júlíus Vífill Ingvarsson':'is','Dov Weissglass':'il','Kim Chol-sam':'kp','Osman Saifullah':'pk','Salim Saifullah Khan':'pk','Riccardo Francolini':'pa',
'Emmanuel Ndahiro':'rw','Muhammad bin Fahd':'sa','Ignacio González González':'es','Jesús Villanueva':'ve','Frank Flannery':'ie','Solomon Humes':'bs','David Ho (businessman)':'ca','Shishir Bajoria':'in',
'Mohan Lal Lohia':'in','Onkar Kanwar':'in','Robbyanto Budiman':'id','Adriano Chimento':'it','Peter Goldstein':'gb','Anthony Gumbiner':'gb','John Jennings (businessman)':'gb','Soulieman Marouf':'gb'}
def cc(flag,title):
    f=flag.strip()
    if not f: return BL.get(title)
    return NM.get(f) or NM.get(flag)
