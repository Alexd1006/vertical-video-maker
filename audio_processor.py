from moviepy.editor import AudioFileClip, concatenate_audioclips
import os
from config import config
from utils import get_supported_files


class AudioProcessor:
    def __init__(self):
        self.audio_clip = None

    def load_audio(self, audio_path: str = None):
        """
        Загружает и обрабатывает аудиофайл
        """
        if audio_path is None:
            # Если путь не указан, ищем в директории
            audio_files = get_supported_files(config.INPUT_AUDIO_DIR, config.SUPPORTED_AUDIO_FORMATS)
            if not audio_files:
                return None
            audio_path = audio_files[0]
        elif os.path.isdir(audio_path):
            # Если передан путь к директории
            audio_files = get_supported_files(audio_path, config.SUPPORTED_AUDIO_FORMATS)
            if not audio_files:
                return None
            audio_path = audio_files[0]
        # Если передан путь к файлу, используем его напрямую

        try:
            self.audio_clip = AudioFileClip(audio_path)
            return self.audio_clip
        except Exception as e:
            print(f"Ошибка загрузки аудио {audio_path}: {e}")
            return None

    def adjust_audio_length(self, audio_clip, target_duration: float):
        """
        Подгоняет длительность аудио под видео
        """
        if audio_clip.duration >= target_duration:
            # Обрезаем аудио
            return audio_clip.subclip(0, target_duration)
        else:
            if config.AUDIO_LOOP:
                # Зацикливаем аудио
                loops = int(target_duration / audio_clip.duration) + 1
                clips = [audio_clip] * loops
                looped_audio = concatenate_audioclips(clips)
                return looped_audio.subclip(0, target_duration)
            else:
                # Просто обрезаем/удлиняем тишиной
                return audio_clip

    def add_fade_effects(self, audio_clip):
        """
        Добавляет fade in/out эффекты к аудио
        """
        return audio_clip.audio_fadein(config.AUDIO_FADE_DURATION).audio_fadeout(config.AUDIO_FADE_DURATION)

    def process_audio_for_video(self, video_duration: float, audio_path: str = None):
        """
        Полный процесс обработки аудио для видео
        """
        audio_clip = self.load_audio(audio_path)
        if audio_clip is None:
            return None

        adjusted_audio = self.adjust_audio_length(audio_clip, video_duration)
        final_audio = self.add_fade_effects(adjusted_audio)

        return final_audio