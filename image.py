from PIL import Image
import os

def convert_transparent_to_white(input_path, output_path=None):
    """
    Convert an image file with transparent background to have a white background.
    
    Args:
        input_path (str): Path to the input image file (PNG, WebP, JPG)
        output_path (str): Path for the output file. If None, will overwrite input file
    """
    try:
        # Open the image
        with Image.open(input_path) as img:
            # Check if image has transparency
            if img.mode in ('RGBA', 'LA') or (img.mode == 'P' and 'transparency' in img.info):
                # Create a white background image
                white_bg = Image.new('RGB', img.size, (255, 255, 255))
                
                # If image is RGBA, composite it over white background
                if img.mode == 'RGBA':
                    white_bg.paste(img, mask=img.split()[-1])  # Use alpha channel as mask
                else:
                    # For other modes, convert to RGBA first
                    img_rgba = img.convert('RGBA')
                    white_bg.paste(img_rgba, mask=img_rgba.split()[-1])
                
                # Save the result
                if output_path is None:
                    output_path = input_path
                
                white_bg.save(output_path, 'PNG')
                print(f"Successfully converted {input_path} to have white background")
                print(f"Saved as: {output_path}")
            else:
                print(f"Image {input_path} does not have transparency - no conversion needed")
                
    except FileNotFoundError:
        print(f"Error: File {input_path} not found")
    except Exception as e:
        print(f"Error processing {input_path}: {str(e)}")

def main():
    # Create 'fixed' folder if it doesn't exist
    fixed_folder = "fixed"
    if not os.path.exists(fixed_folder):
        os.makedirs(fixed_folder)
        print(f"Created folder: {fixed_folder}")
    
    # Get all image files in current directory (PNG, WebP, JPG)
    current_dir = os.getcwd()
    image_extensions = ('.png', '.webp', '.jpg', '.jpeg')
    image_files = [f for f in os.listdir(current_dir) 
                   if f.lower().endswith(image_extensions)]
    
    if not image_files:
        print("No PNG, WebP, or JPG files found in current directory")
        return
    
    print(f"Found {len(image_files)} image files to process")
    
    processed_count = 0
    for image_file in image_files:
        input_path = os.path.join(current_dir, image_file)
        
        # Determine output format and path
        file_name = os.path.splitext(image_file)[0]
        output_path = os.path.join(fixed_folder, f"{file_name}.png")
        
        print(f"\nProcessing: {image_file}")
        
        # Check if image has transparency and needs fixing
        try:
            with Image.open(input_path) as img:
                has_transparency = (img.mode in ('RGBA', 'LA') or 
                                  (img.mode == 'P' and 'transparency' in img.info))
                
                if has_transparency:
                    # Convert and save to fixed folder as PNG
                    convert_transparent_to_white(input_path, output_path)
                    processed_count += 1
                else:
                    print(f"  {image_file} - No transparency detected, skipping")
                    
        except Exception as e:
            print(f"  Error processing {image_file}: {str(e)}")
    
    print(f"\nProcessing complete! {processed_count} files were converted and saved to '{fixed_folder}' folder")

if __name__ == "__main__":
    main()
