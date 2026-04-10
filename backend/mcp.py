def nl_to_sql(query: str):
    q = query.lower()

    if "trending" in q:
        return """
        SELECT topic, SUM(views) as total_views
        FROM articles
        WHERE created_at >= NOW() - INTERVAL '30 days'
        GROUP BY topic
        ORDER BY total_views DESC
        LIMIT 5;
        """

    if "compare" in q:
        return """
        SELECT topic, SUM(views), SUM(likes)
        FROM articles
        GROUP BY topic;
        """

    if "daily views" in q:
        return """
        SELECT DATE(created_at), SUM(views)
        FROM articles
        WHERE topic='AI'
        GROUP BY DATE(created_at)
        ORDER BY DATE(created_at);
        """

    return "SELECT * FROM articles LIMIT 5;"