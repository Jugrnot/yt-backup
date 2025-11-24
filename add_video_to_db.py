import sqlite3
import argparse

# Path to your yt-backup database file
DB_PATH = "/home/elesjuan/yt-backup/yt-backup.db"

def add_video(video_id, channel_id):
    """Adds a video to the database and marks it for download."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    try:
        # Insert video into the database
        cursor.execute(
            """
            INSERT INTO videos (video_id, channel_id, downloaded, flagged_for_download)
            VALUES (?, ?, 0, 1)
            ON CONFLICT(video_id) DO UPDATE SET flagged_for_download=1, downloaded=0;
            """,
            (video_id, channel_id)
        )

        conn.commit()
        print(f"Video {video_id} added and flagged for download.")
    except sqlite3.Error as e:
        print(f"Database error: {e}")
    finally:
        conn.close()

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Manually add a YouTube video to the yt-backup database.")
    parser.add_argument("video_id", help="YouTube video ID (e.g., HBP_gxIZHlk)")
    parser.add_argument("channel_id", help="YouTube channel ID (e.g., UCtM5z2gkrGRuWd0JQMx76qA)")

    args = parser.parse_args()
    add_video(args.video_id, args.channel_id)
