# This is a small python runner that lets you execute any Cypher command in the Movie database.
from neo4j import GraphDatabase
from neo4j.graph import Node, Relationship, Path

URI = "bolt://localhost:7687" # You may have to edit these!
AUTH = ("neo4j", "password") # You may have to edit these!

driver = GraphDatabase.driver(URI, auth=AUTH)
try:
    driver.verify_connectivity()
except Exception as e:
    print(f"Error: {e}")

print("Connected to the database\n")
database_name = "movies-50" # You may have to edit this if you used a different version of the movie dataset!

def run_query(driver, query, database_name):
    try:
        records, summary, keys = driver.execute_query(query, database_=database_name)
        if not records:
            print("No records returned")
            return
        print(f"\nReturned {len(records)} records:\n")
        for record in records:
            printed_nodes = set() # we dont want nodes to print on their own if we return a relationship
            for _, v in record.items():
                if isinstance(v, Path): # If this is a path, print it nicely
                    nodes = list(v.nodes)
                    edges = list(v.relationships)
                    start_label = nodes[0].get("name") or nodes[0].get("title") or "UNKNOWN"
                    end_label = nodes[1].get("name") or nodes[1].get("title") or "UNKNOWN"
                    print(f"{start_label}-[{edges[0].type}]->{end_label}")
                    
                    printed_nodes.add(nodes[0]["id"])
                    printed_nodes.add(nodes[1]["id"])
                elif isinstance(v, Relationship):
                    start_label = v.start_node.get("name") or v.start_node.get("title") or "UNKNOWN"
                    end_label = v.end_node.get("name") or v.end_node.get("title") or "UNKNOWN"
                    print(f"{start_label}-[{v.type}]->{end_label}")
                    
                    printed_nodes.add(v.start_node["id"])
                    printed_nodes.add(v.end_node["id"])
            for _, v in record.items():
                if isinstance(v, Node):
                    node_id = v.get("id")
                    if node_id not in printed_nodes:
                        start_label = v.get("name") or v.get("title") or "UNKNOWN"
                        print(f"{start_label}")
                        printed_nodes.add(node_id)
                else:
                    if not isinstance(v, Relationship) and not isinstance(v, Path):
                        print(v) # Handles plain properties like name, title, born, etc
        print(f"\nCompleted in {summary.result_available_after}ms\n")
    except Exception as e:
        print(f"Error: {e}")

while True:
    print("\nType a Cypher query below, or 'exit' to quit.\n")
    query = input(f"{database_name}> ").strip()
    if query.lower() == "exit":
        print("Exiting...")
        break
    if not query:
        continue
    run_query(driver, query, database_name)

driver.close()