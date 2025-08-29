from PIL import Image
import sys
import os

def compress_gif(input_path, output_path, max_size_mb=20, resize_factor=1.0, max_colors=256, optimize=True):
    gif = Image.open(input_path)
    frames = []
    
    try:
        while True:
            frame = gif.copy()
            if resize_factor < 1:
                new_size = (int(frame.width * resize_factor), int(frame.height * resize_factor))
                frame = frame.resize(new_size, Image.ANTIALIAS)
            frame = frame.convert("P", palette=Image.ADAPTIVE, colors=max_colors)
            frames.append(frame)
            gif.seek(gif.tell() + 1)
    except EOFError:
        pass
    
    frames[0].save(
        output_path,
        save_all=True,
        append_images=frames[1:],
        optimize=optimize,
        loop=0
    )
    
    while os.path.getsize(output_path) > max_size_mb * 1024 * 1024:
        if max_colors > 64:
            max_colors -= 32
        elif resize_factor > 0.5:
            resize_factor -= 0.1
        else:
            break
        
        frames = []
        gif.seek(0)
        try:
            while True:
                frame = gif.copy()
                if resize_factor < 1:
                    new_size = (int(frame.width * resize_factor), int(frame.height * resize_factor))
                    frame = frame.resize(new_size, Image.ANTIALIAS)
                frame = frame.convert("P", palette=Image.ADAPTIVE, colors=max_colors)
                frames.append(frame)
                gif.seek(gif.tell() + 1)
        except EOFError:
            pass
        
        frames[0].save(
            output_path,
            save_all=True,
            append_images=frames[1:],
            optimize=optimize,
            loop=0
        )

if __name__ == '__main__':
    if len(sys.argv) != 3:
        print("Usage: python compress_gif.py input.gif output.gif")
        sys.exit(1)
    input_gif = sys.argv[1]
    output_gif = sys.argv[2]
    if not os.path.isfile(input_gif):
        print(f"Input file not found: {input_gif}")
        sys.exit(1)
    output_dir = os.path.dirname(output_gif)
    if output_dir and not os.path.exists(output_dir):
        print(f"Output directory does not exist: {output_dir}")
        sys.exit(1)
    compress_gif(input_gif, output_gif)
    print(f"Compressed GIF saved to {output_gif}")
