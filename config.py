from pathlib import Path


PROJECT_DIR = Path(__file__).resolve().parent
TEST_MODE = '1'
USER_MODE = '2'

# Для каждого режима указаны исходное изображение и результат кодирования.
IMAGE_PATHS = {
    TEST_MODE: (
        PROJECT_DIR / 'test_images' / 'Mona_Lisa.jpg',
        PROJECT_DIR / 'test_images' / 'Mona_Lisa_shifr.png',
    ),
    USER_MODE: (
        PROJECT_DIR / 'user_images' / 'Image.png',
        PROJECT_DIR / 'user_images' / 'Image_with_shifr.png',
    ),
}

IMAGE_MODE = 'RGB'
RGB_CHANNELS = [('R', 'red'), ('G', 'green'), ('B', 'blue')]
HISTOGRAM_BINS = 256
HISTOGRAM_SIZE = (9, 7)
