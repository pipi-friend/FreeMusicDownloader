from pydub import AudioSegment

def m4a_to_mp3(m4a_file, mp3_file):
    try:
        audio = AudioSegment.from_file(m4a_file, format="m4a")
        audio.export(mp3_file, format="mp3")
    except:
        audio = AudioSegment.from_file(m4a_file, format="flac")
        audio.export(mp3_file, format="mp3")

