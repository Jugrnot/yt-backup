import sys
import mysql.connector

def mark_not_download_required(video_id):
    try:
        # Connect to MySQL database
        conn = mysql.connector.connect(
            host="127.0.0.1",
            user="elesjuan",
            password="dMMtrwUg6GkkLD3y",
            database="mydatabase"
        )
        cursor = conn.cursor()

        # Update query
        update_query = """
        UPDATE videos 
        SET download_required = 0 
        WHERE video_id = %s;
        """
        cursor.execute(update_query, (video_id,))
        conn.commit()

        if cursor.rowcount > 0:
            print(f"Successfully updated {video_id} to not require download.")
        else:
            print(f"Video ID {video_id} not found or already set to 0.")

    except mysql.connector.Error as err:
        print(f"Error: {err}")
    finally:
        cursor.close()
        conn.close()

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python3 nodownload.py <YouTube Video ID>")
        sys.exit(1)
    
    video_id = sys.argv[1]
    mark_not_download_required(video_id)
