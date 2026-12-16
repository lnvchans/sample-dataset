import os
import soundfile as sf
import csv

n = 0
with open('dataset.csv', 'w', newline='', encoding='utf-8') as file:
    writer = csv.writer(file)
    writer.writerow(['name', 'category', 'duration', 'sample_rate', 'channels', 'size_kb'])

    for folder, dirs, files in os.walk('samples'):
        dirs.sort()
        for name in sorted(files):
            if name.lower().endswith('.wav'):
                path = os.path.join(folder, name)
                try:
                    sound = sf.info(path)
                    rate = sound.samplerate
                    duration = sound.duration
                    channels = sound.channels
                    size = os.path.getsize(path) / 1024
                    category = os.path.basename(folder)
                    writer.writerow([name, category, round(duration, 3), rate, channels, round(size, 2)])
                    n += 1
                except (RuntimeError, OSError):
                    print('не удалось прочитать', name)

print('собрано сэмплов:', n)
