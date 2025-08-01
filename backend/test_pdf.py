#!/usr/bin/env python3
"""
Simple PDF reader test to verify the PDF file can be processed
"""

try:
    import PyPDF2
    import os
    
    pdf_path = "AI Sector-Specific Programs_Course Guide.pdf"
    
    print("🔍 Testing PDF reading...")
    print(f"📄 PDF file: {pdf_path}")
    
    if os.path.exists(pdf_path):
        print("✅ PDF file found!")
        
        # Try to read the PDF
        with open(pdf_path, 'rb') as pdf_file:
            pdf_reader = PyPDF2.PdfReader(pdf_file)
            
            print(f"📊 Number of pages: {len(pdf_reader.pages)}")
            
            # Extract text from first page
            if len(pdf_reader.pages) > 0:
                first_page = pdf_reader.pages[0]
                text = first_page.extract_text()
                
                print("\n📖 First 500 characters from page 1:")
                print("-" * 50)
                print(text[:500])
                print("-" * 50)
                
                print(f"\n✅ PDF reading successful!")
                print(f"📝 Total text length from first page: {len(text)} characters")
            else:
                print("❌ PDF has no pages")
    else:
        print(f"❌ PDF file not found at: {os.path.abspath(pdf_path)}")
        
except ImportError as e:
    print(f"❌ Missing required library: {e}")
    print("💡 You may need to install PyPDF2: pip install PyPDF2")
except Exception as e:
    print(f"❌ Error reading PDF: {str(e)}")
