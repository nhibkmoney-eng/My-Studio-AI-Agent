"""File size estimate. Estimate decimal MB from the bitrates. Excludes container overhead."""

seconds, video_kbps, audio_kbps = 60, 4000, 192
mb = seconds*(video_kbps+audio_kbps)/8000
print(f'{mb:.2f} MB')
