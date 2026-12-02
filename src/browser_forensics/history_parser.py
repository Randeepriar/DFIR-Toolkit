from datetime import datetime, timedelta


CHROME_EPOCH = datetime(
    1601,
    1,
    1
)


def convert_chrome_timestamp(timestamp):
    if not timestamp:
        return None

    try:
        converted_time = (
            CHROME_EPOCH
            + timedelta(microseconds=timestamp)
        )

        return converted_time.isoformat()

    except (TypeError, ValueError, OverflowError):
        return None


def extract_history(connection):
    cursor = connection.cursor()

    cursor.execute(
        """
        SELECT
            urls.id,
            urls.url,
            urls.title,
            urls.visit_count,
            visits.visit_time
        FROM urls
        LEFT JOIN visits
            ON urls.id = visits.url
        ORDER BY visits.visit_time
        """
    )

    history = []

    for row in cursor.fetchall():

        history.append({
            "id": row[0],
            "url": row[1],
            "title": row[2],
            "visit_count": row[3],
            "visit_time": convert_chrome_timestamp(
                row[4]
            ),
        })

    return history