import yt_dlp
url = "video_url"
ydl_opts = {
    'format': 'bestvideo+bestaudio/best',
    'merge_output_format': 'mp4',
    'outtmpl': '%(title)s.%(ext)s',
    'ffmpeg_location': r'.\\ffmpeg\\bin'
}
with yt_dlp.YoutubeDL(ydl_opts) as ydl:
    ydl.download([url])