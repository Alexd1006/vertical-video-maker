from moviepy.editor import ImageClip, concatenate_videoclips
import os
from datetime import datetime
from tqdm import tqdm
from config import config
from image_processor import ImageProcessor
from audio_processor import AudioProcessor
from utils import clean_temp_directory, format_time


class VideoCreator:
    def __init__(self):
        self.image_processor = ImageProcessor()
        self.audio_processor = AudioProcessor()

    def create_video(self, output_path=None, images=None, audio_path=None):
        """
        Создает видео из изображений с аудио
        """
        clean_temp_directory()

        # Обрабатываем изображения
        if images is None:
            processed_images = self.image_processor.process_all_images()
        else:
            processed_images = []
            for i, image_path in enumerate(images):
                temp_path = os.path.join(config.TEMP_DIR, f"processed_{i:03d}.jpg")
                processed_path = self.image_processor.process_single_image(image_path, temp_path)
                if processed_path:
                    processed_images.append(processed_path)

        if not processed_images:
            raise ValueError("Не удалось обработать ни одного изображения")

        # Создаем видеоклипы
        clips = []
        for image_path in processed_images:
            clip = ImageClip(image_path, duration=config.IMAGE_DURATION)
            clips.append(clip)

        # Объединяем клипы
        final_video = concatenate_videoclips(clips, method="compose")

        # Добавляем аудио
        audio_clip = self.audio_processor.process_audio_for_video(final_video.duration, audio_path)
        if audio_clip:
            final_video = final_video.set_audio(audio_clip)

        # Генерируем имя файла
        if output_path is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            output_filename = f"vertical_video_{timestamp}.mp4"
            output_path = os.path.join(config.OUTPUT_DIR, output_filename)

        # Экспортируем
        if config.SHOW_PROGRESS:
            print(f"Экспорт видео ({format_time(final_video.duration)})...")

        final_video.write_videofile(
            output_path,
            fps=config.VIDEO_FPS,
            codec=config.VIDEO_CODEC,
            audio_codec=config.AUDIO_CODEC,
            preset=config.VIDEO_PRESET,
            bitrate=config.VIDEO_BITRATE,
            threads=4,
            verbose=False,
            logger=None
        )

        # Очищаем
        for clip in clips:
            clip.close()
        final_video.close()
        if audio_clip:
            audio_clip.close()

        clean_temp_directory()
        return output_path

    def create_video_from_config(self):
        return self.create_video()