import fitz  # PyMuPDF

class PDFReader:
    def extract_text(self, pdf_path):
        """Extract text from PDF file"""
        try:
            text = ""
            doc = fitz.open(pdf_path)
            
            for page_num in range(len(doc)):
                page = doc[page_num]
                text += page.get_text()
            
            doc.close()
            
            # Clean up the text
            text = text.strip()
            
            return text
        
        except Exception as e:
            print(f"Error reading PDF: {str(e)}")
            return None
