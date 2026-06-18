"""Cypher warm-ups against the M9B recipe vocabulary.

Each function returns a Cypher query string and, where needed, a
parameter dictionary. The autograder runs these queries against the
recipes_mini.cypher fixture and checks the returned rows.
"""


def q1_list_recipes() -> str:
    """Q1 — Return every recipe in the graph by name.

    Result-set shape:
        name

    One row per :Recipe node.
    """
    return """
    MATCH (r:Recipe)
    RETURN r.name AS name
    """


def q2_filter_by_cuisine(cuisine_name: str) -> tuple[str, dict]:
    """Q2 — Return recipe names whose direct cuisine matches cuisine_name.

    This query checks only the direct :OF_CUISINE relationship.
    It does not follow :SUBCLASS_OF. That hierarchy traversal is Q3.
    """
    cypher = """
    MATCH (r:Recipe)-[:OF_CUISINE]->(c:Cuisine {name: $cuisine})
    RETURN r.name AS name
    """
    params = {"cuisine": cuisine_name}

    return cypher, params


def q3_subclass_traversal(cuisine_name: str) -> tuple[str, dict]:
    """Q3 — Return recipe names whose cuisine is cuisine_name or a subclass.

    Example:
        If cuisine_name is "Chinese", this should include recipes tagged
        directly as Chinese and recipes tagged as Sichuan, because:
        Sichuan -[:SUBCLASS_OF]-> Chinese
    """
    cypher = """
    MATCH (r:Recipe)-[:OF_CUISINE]->(:Cuisine)-[:SUBCLASS_OF*0..]->(:Cuisine {name: $cuisine})
    RETURN r.name AS name
    """
    params = {"cuisine": cuisine_name}

    return cypher, params