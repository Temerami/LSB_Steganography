from PIL import Image

from config import IMAGE_MODE, IMAGE_PATHS, USER_MODE


def choose_image(path):
    """Загружает изображение в режиме RGB."""
    with Image.open(path) as image:
        return image.convert(IMAGE_MODE)


def get_path(mode):
    """Возвращает путь к исходному изображению для выбранного режима."""
    original_path, _ = IMAGE_PATHS[mode]
    if mode == USER_MODE:
        while True:
            path = input('\nEnter path of image: ')
            # Здесь используется конструкция try-except.
            try:
                image = choose_image(path)
            except (OSError, ValueError):
                print('Invalid path')
                continue

            # Сюда доходим только если в try не произошло ошибки.
            original_path.parent.mkdir(parents=True, exist_ok=True)
            image.save(original_path)
            break
    return original_path
