import os
import subprocess
import tempfile
import shutil

def compile_latex(latex_code, output_filename):
    """
    Attempts to compile LaTeX code to PDF using installed pdflatex.
    Returns path to PDF if successful, else returns None.
    """
    # 1. Check if pdflatex is installed
    if not shutil.which("pdflatex"):
        return None, "Compiler not found. Please install TeX Live or use Overleaf."

    # 2. Create temp directory
    with tempfile.TemporaryDirectory() as temp_dir:
        # Write .tex file
        tex_path = os.path.join(temp_dir, "document.tex")
        with open(tex_path, "w", encoding="utf-8") as f:
            f.write(latex_code)
            
        # 3. Compile (Run twice for references/formatting)
        try:
            subprocess.run(
                ["pdflatex", "-interaction=nonstopmode", "document.tex"], 
                cwd=temp_dir, 
                stdout=subprocess.DEVNULL,
                check=True
            )
        except subprocess.CalledProcessError:
            return None, "LaTeX Syntax Error. The AI generated invalid code."
            
        # 4. Move PDF to safe location
        pdf_name = "document.pdf"
        temp_pdf = os.path.join(temp_dir, pdf_name)
        
        if os.path.exists(temp_pdf):
            final_path = os.path.abspath(output_filename)
            shutil.copy(temp_pdf, final_path)
            return final_path, "Success"
            
    return None, "Unknown Error"