import io
import markdown
from xhtml2pdf import pisa

def markdown_to_pdf(md_text: str) -> bytes:
    """Converte uma string Markdown para PDF (bytes) usando xhtml2pdf."""
    html_body = markdown.markdown(md_text)
    
    # CSS injetado para melhor visualização profissional
    html_content = f"""
    <html>
    <head>
    <style>
        @page {{
            size: a4 portrait;
            margin: 2cm;
        }}
        body {{ 
            font-family: Helvetica, Arial, sans-serif; 
            font-size: 11pt;
            line-height: 1.6;
            color: #2c3e50;
        }}
        h1 {{ color: #1a252f; font-size: 22pt; text-align: center; margin-bottom: 20px; }}
        h2 {{ color: #2980b9; font-size: 16pt; border-bottom: 2px solid #ecf0f1; padding-bottom: 5px; margin-top: 30px; }}
        h3 {{ color: #34495e; font-size: 13pt; margin-top: 20px; }}
        blockquote {{ 
            background-color: #f8f9fa;
            border-left: 4px solid #3498db; 
            margin: 1.5em 0; 
            padding: 1em 1em 1em 1.5em; 
            font-style: italic;
            color: #555555;
        }}
        hr {{ border-top: 1px solid #ecf0f1; margin: 30px 0; }}
        ul, ol {{ margin-bottom: 15px; padding-left: 20px; }}
        li {{ margin-bottom: 5px; }}
        p {{ margin-bottom: 15px; text-align: justify; }}
    </style>
    </head>
    <body>
        {html_body}
    </body>
    </html>
    """
    
    result = io.BytesIO()
    # Converte o HTML estilizado para um buffer de PDF
    pisa_status = pisa.CreatePDF(io.StringIO(html_content), dest=result)
    
    if pisa_status.err:
        raise Exception(f"Erro ao gerar PDF: {pisa_status.err}")
        
    return result.getvalue()
