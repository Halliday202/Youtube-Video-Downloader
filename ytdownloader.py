import yt_dlp
import sys
import ffmpeg 

def download_video(url):
    """Downloads a YouTube video as an MP4 file."""
    
    ydl_opts = {
        'format': 'bestvideo[ext=mp4][height<=1080]+bestaudio[ext=m4a]/best[ext=mp4]/best',
        'postprocessors': [{
            'key': 'FFmpegVideoConvertor',
            'preferedformat': 'mp4',
        }],
        'merge_output_format': 'mp4',
        'outtmpl': '%(title)s.%(ext)s',
        'quiet': False
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            print("Fetching video info...")
            ydl.download([url])
            print("✅ Download complete!")
    except yt_dlp.utils.DownloadError as e:
        print(f"❌ Error: {e}")
        print("Please check if the URL is correct and the video is public.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    print("--- Youtube Video Downloader ---")
    
    link = ""
    # Handle command-line argument first
    if len(sys.argv) > 1:
        link = sys.argv[1]
        print(f"Link found from argument: {link}")
    else:
        # --- MODIFIED SECTION START ---
        # If no command-line arg, loop until a valid link is provided
        while not link:
            link = input("Paste YouTube link: ").strip()
            if not link:
                print("❌ A link is required. Please try again.")
        # --- MODIFIED SECTION END ---

    # Proceed with the download once a link is secured
    download_video(link)