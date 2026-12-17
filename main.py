import os
import sys

CARD = "Cannot send text: dictating while eating peanut butter, phone heard 'send nudes'"

def main():
    content = CARD + '\n'
    if not (1 <= len(content) <= 200 and content.strip()):
        raise ValueError('validation failed')
    
    out_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.sep.join([out_dir, 'entry.txt'])
    
    with open(out_path, 'w', encoding='utf-8') as f:
        f.write(content)
    
    if out_dir != '/output':
        try:
            os.makedirs('/output', exist_ok=True)
            with open('/output/entry.txt', 'w', encoding='utf-8') as f:
                f.write(content)
        except OSError:
            pass
    
    print(f'{out_path} {len(content)}')

if __name__ == '__main__':
    main()
