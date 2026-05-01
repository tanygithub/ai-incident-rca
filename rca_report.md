**Root cause:** The application experienced a database connection timeout due to the connection pool being exhausted.

**Top 3 contributing factors:**
1. Insufficient database connection pool size.
2. Increased load on the payment service leading to higher database connection usage.
3. Potential slow response time from the database server.

**Exact fix steps:**
1. Increase the database connection pool size to accommodate the load.
2. Investigate and optimize the database queries to reduce response time.
3. Implement connection pooling best practices and monitor the connection usage to prevent future exhaustion.