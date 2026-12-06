import zipfile, xml.etree.ElementTree as ET, sys, os

def extract_text_from_docx(docx_path):
    with zipfile.ZipFile(docx_path) as docx_zip:
        # document.xml contains the main text
        with docx_zip.open('word/document.xml') as doc_xml:
            tree = ET.parse(doc_xml)
            root = tree.getroot()
            # Namespaces
            ns = {'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
            texts = []
            for paragraph in root.findall('.//w:p', ns):
                paragraph_text = []
                for node in paragraph.iter():
                    if node.tag == f"{{{ns['w']}}}t":
                        paragraph_text.append(node.text)
                if paragraph_text:
                    texts.append(''.join(paragraph_text))
            return '\n'.join(texts)

if __name__ == '__main__':
    if len(sys.argv) != 2:
        print('Usage: python extract_docx.py <path_to_docx>')
        sys.exit(1)
    docx_path = sys.argv[1]
    if not os.path.isfile(docx_path):
        print(f'File not found: {docx_path}')
        sys.exit(1)
    print(extract_text_from_docx(docx_path))
