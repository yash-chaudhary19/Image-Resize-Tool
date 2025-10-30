import os
from PIL import Image

def resize_images(input_folder, output_folder, size=(800, 800), new_format=None):
    """
    Resize and convert all images in a folder.
    :param input_folder: Path of the folder with images
    :param output_folder: Path to save resized images
    :param size: Tuple (width, height)
    :param new_format: Optional (e.g., 'PNG', 'JPEG')
    """

    if not os.path.exists(output_folder):
        os.makedirs(output_folder)

    for file_name in os.listdir(input_folder):
        if file_name.lower().endswith(('.jpg', '.jpeg', '.png', '.bmp', '.gif', '.webp')):
            try:
                image_path = os.path.join(input_folder, file_name)
                with Image.open(image_path) as img:
                    # Resize the image
                    img_resized = img.resize(size)

                    # Prepare output file name
                    base_name, ext = os.path.splitext(file_name)
                    output_name = f"{base_name}.{new_format.lower()}" if new_format else file_name
                    output_path = os.path.join(output_folder, output_name)

                    # Save resized image
                    img_resized.save(output_path, new_format if new_format else img.format)
                    print(f"✅ Saved: {output_path}")

            except Exception as e:
                print(f"❌ Error processing {file_name}: {e}")


if __name__ == "__main__":
    input_folder = "images"           # Folder containing input images
    output_folder = "resized_images"  # Folder to save output images
    size = (600, 600)                 # Resize dimensions
    new_format = "PNG"                # Optional format change (set to None to keep same)

    resize_images(input_folder, output_folder, size, new_format)