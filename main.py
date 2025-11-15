from neo4j import GraphDatabase, RoutingControl

def add_friend(driver, name, friend_name):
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
with GraphDatabase.driver(URI, auth=AUTH, database=DATABASE) as driver:     
    add_friend(driver, "Arthur", "Guinevere")        
    add_friend(driver, "Arthur", "Lancelot")  
    add_friend(driver, "Arthur", "Merlin")   
    add_friend(driver, "Arthur", "Green Knight")   
    print_friends(driver, "Arthur")     