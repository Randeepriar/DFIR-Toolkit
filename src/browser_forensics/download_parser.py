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


def extract_downloads(connection):
    cursor = connection.cursor()

    cursor.execute(
        """
        SELECT
            downloads.id,
            downloads.target_path,
            downloads.total_bytes,
            downloads.start_time,
            downloads.end_time
        FROM downloads
        ORDER BY downloads.start_time
        """
    )

    downloads = []

    for row in cursor.fetchall():

        downloads.append({
            "id": row[0],
            "target_path": row[1],
            "total_bytes": row[2],
            "start_time": convert_chrome_timestamp(
                row[3]
            ),
            "end_time": convert_chrome_timestamp(
                row[4]
            ),
        })

    return downloads