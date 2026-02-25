import yt_dlp
import os

def download_video(url, save_path):
    try:
        if not os.path.exists(save_path):
            os.makedirs(save_path)

        ydl_opts = {
            'outtmpl': os.path.join(save_path, '%(title)s.%(ext)s'),
            'format': 'best'
        }

        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])

        print("Download completed successfully!")

    except Exception as e:
        print("Error:", e)


url = "https://youtube.com/shorts/tXb3HQ0tCPw?si=X-wQUYmGJmjCjZu2"
save_path = "C:/Users/deepi/Downloads/youtube_downloader"

download_video(url, save_path)