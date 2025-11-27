# data_agnostic_analyst/data_loader/unstructured_text_loader.py
import docx # For .docx files
import os

class UnstructuredTextLoader:
    def load(self, filepath):
        """Loads text from various unstructured text files (txt, docx)."""
        file_extension = os.path.splitext(filepath)[1].lower()
        try:
            if file_extension == '.txt':
                with open(filepath, 'r', encoding='utf-8') as f:
                    return f.read()
            elif file_extension == '.docx':
                doc = docx.Document(filepath)
                full_text = []
                for para in doc.paragraphs:
                    full_text.append(para.text)
                return '\n'.join(full_text)
            else:
                print(f"Unsupported unstructured text file type: {file_extension}")
                return None
        except Exception as e:
            print(f"Error loading unstructured text from {filepath}: {e}")
            return None