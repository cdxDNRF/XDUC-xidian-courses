import argparse
import chardet
import codecs

def detect_and_convert(input_file, encoding=None):
    if encoding is None:
        with open(input_file, 'rb') as f:
            result = chardet.detect(f.read())
        encoding = result['encoding']

    with codecs.open(input_file, 'r', encoding=encoding) as f:
        content = f.read()

    output_file = input_file.replace('.txt', '.utf8') if input_file.endswith('.txt') else input_file + '.utf8'
    with codecs.open(output_file, 'w', encoding='utf-8') as f:
        f.write(content)

    print(f"已将 {input_file} 转换为 UTF-8 并保存为 {output_file}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description='Convert a file to UTF-8 encoding.')
    parser.add_argument('input_file', type=str, help='The input file to convert.')
    parser.add_argument('--encoding', type=str, help='The encoding of the input file. If not specified, it will be detected automatically.')
    args = parser.parse_args()

    detect_and_convert(args.input_file, args.encoding)