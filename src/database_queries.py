# ==========================================================
# Database Queries
#
# Responsibilities:
# - SQL access
# - Portfolio retrieval
# - Structured data access
#
# No business logic.
# ==========================================================
import sqlite3


DB_PATH = "data/documents/meridian_wealth.db"


def query_db(
    query,
    params=None
):

    conn = sqlite3.connect(
        DB_PATH
    )

    conn.row_factory = (
        sqlite3.Row
    )

    cur = conn.cursor()

    cur.execute(
        query,
        params or []
    )

    rows = [
        dict(r)
        for r
        in cur.fetchall()
    ]

    conn.close()

    return rows

def get_client_portfolio(client_id):
    """Get full portfolio for a client with enriched market data."""

    client = query_db(
        "SELECT * FROM clients WHERE client_id = ?",
        (client_id,),
    )

    if not client:
        return None

    holdings = query_db(
        """
        SELECT
            h.ticker,
            h.company_name,
            h.shares,
            h.avg_cost_basis,
            h.current_price,
            h.sector,
            h.purchase_date,
            m.ytd_return_pct,
            m.pe_ratio,
            m.analyst_rating,
            m.high_52w,
            m.low_52w

        FROM holdings h

        LEFT JOIN market_data m
        ON h.ticker = m.ticker

        WHERE h.client_id = ?

        ORDER BY
        (
            h.shares * h.current_price
        ) DESC
        """,
        (client_id,),
    )

    return {
        "client": client[0],
        "holdings": holdings,
    }


def search_market_data(query):
    """Search market data by ticker, sector, or company name."""

    q = query.upper().strip()

    results = query_db(
        "SELECT * FROM market_data WHERE ticker = ?",
        (q,),
    )

    if not results:

        results = query_db(
            """
            SELECT *
            FROM market_data

            WHERE
            UPPER(sector) LIKE ?

            OR
            UPPER(company_name) LIKE ?

            OR
            ticker LIKE ?
            """,
            (
                f"%{q}%",
                f"%{q}%",
                f"%{q}%"
            ),
        )

    return results