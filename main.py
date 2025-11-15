from neo4j import GraphDatabase, RoutingControl
from src.utils import df_map

company_map = df_map()

def add_friend_with_params(driver, name, friend_name):
    """ with gui-database """
    params = {
        "name": name,
        "friend_name": friend_name
    }

    driver.execute_query(
        "MERGE (a:Person {name: $name}) "
        "MERGE (friend:Person {name: $friend_name}) "
        "MERGE (a)-[:KNOWS]->(friend)",
        parameters_=params,        
    )

def add_friend_with_dict(driver):
    driver.execute_query(
        """
        UNWIND $company_map as entry
        MERGE (p:Person {name: entry.name, position: entry.position, education: entry.education, color: entry.color})
        WITH entry, p
        WHERE entry.works_for IS NOT NULL
        MERGE (p2:Person {name: entry.works_for})
        MERGE (p)-[:WORKS_FOR]->(p2)
        """,
        parameters_={"company_map": company_map},        
    )    

def print_friends(driver, name):
    records, _, _ = driver.execute_query(
        "MATCH (a:Person)-[:KNOWS]->(friend) WHERE a.name = $name "
        "RETURN friend.name ORDER BY friend.name",
        name=name, database_="gui-database", routing_=RoutingControl.READ,
    )
    for record in records:
        print(record['friend.name'])

URI = "neo4j://localhost:7687"
AUTH = ("neo4j", "123456")
DATABASE="gui-database"

# Gerenciador de Contexto
# Merge realiza REPLACE ou criará novos nós diferentes dos parametros iniciais
# Create cria novos nós 
# First Test
## with GraphDatabase.driver(URI, auth=AUTH, database=DATABASE) as driver:     
##     add_friend(driver, "Arthur", "Guinevere")        
##     add_friend(driver, "Arthur", "Lancelot")  
##     add_friend(driver, "Arthur", "Merlin")   
##     add_friend(driver, "Arthur", "Green Knight")   
##     print_friends(driver, "Arthur")  
# 
with GraphDatabase.driver(URI, auth=AUTH, database=DATABASE) as driver:
       add_friend_with_dict(driver)
       print('Concluido!')


