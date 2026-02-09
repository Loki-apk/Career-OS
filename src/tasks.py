from langchain_core.prompts import ChatPromptTemplate

class CareerTasks:
    
    def analyze_job_fit(self):
        return ChatPromptTemplate.from_template(
            """
            Role: Senior Career Strategist.
            Task: Analyze the Resume vs JD.
            Output: JSON ONLY {{ "match_score": 0-100, "missing_keywords": ["k1", "k2"] }}
            
            JD: {jd}
            Resume: {resume}
            """
        )

    def reverse_engineer_template(self):
        return ChatPromptTemplate.from_template(
            """
            Role: LaTeX Architect.
            Task: Create a LaTeX template structure based on the input text layout.
            Rules: 
            1. Use \\documentclass{{article}}.
            2. Use \\usepackage[margin=0.5in]{{geometry}} to ensure it fits on ONE PAGE.
            3. Return ONLY the Preamble and Structure with %CONTENT_HERE% placeholders.
            
            Input Text: {resume}
            """
        )

    def write_optimized_content(self):
        return ChatPromptTemplate.from_template(
            """
            Role: Professional Resume Writer.
            Task: Rewrite the resume content.
            
            CRITICAL RULES:
            1. STRICTLY 1-PAGE LIMIT. (Summarize old roles).
            2. Integrate these keywords: {keywords}.
            3. Use Strong Action Verbs.
            4. Output: Markdown/Plain text.
            
            Resume: {resume}
            """
        )

    def compile_final_resume(self):
        return ChatPromptTemplate.from_template(
            """
            Role: Compiler.
            Task: Merge Content into Template.
            Template: {template}
            Content: {content}
            Output: Raw LaTeX code. No ``` marks.
            """
        )

    def write_student_cover_letter(self):
        return ChatPromptTemplate.from_template(
            """
            Role: Expert LaTeX Typesetter & Professional Writer.
            Task: Write a cover letter for the Candidate based on the JD.
            
            STRICT FORMATTING RULES:
            1. Use the LaTeX template below EXACTLY.
            2. Extract Candidate details (Name, Email, Phone, LinkedIn) from the Resume.
            3. Extract Company Name/Position from the JD.
            4. Use \\today for the date.
            
            TONE & CONTENT:
            - Humble, eager student tone ("I am excited to translate my academic background...").
            - No "AI fluff" (Avoid: "delving", "tapestry", "testament").
            - Max 250 words for the body.
            
            LATEX TEMPLATE TO USE:
            ========================
            \\documentclass[11pt,a4paper]{{article}}
            \\usepackage[utf8]{{inputenc}}
            \\usepackage[margin=1in]{{geometry}}
            \\usepackage{{parskip}} % Adds space between paragraphs
            \\usepackage{{hyperref}}
            
            \\begin{{document}}
            
            % --- HEADER (Centered Professional) ---
            \\begin{{center}}
                {{\\Huge \\textbf{{ [CANDIDATE_NAME] }}}} \\\\[4pt]
                [CITY], [COUNTRY] $\\cdot$ [PHONE] \\\\[2pt]
                \\href{{mailto:[EMAIL]}}{{[EMAIL]}} $\\cdot$ \\href{{[LINKEDIN_URL]}}{{LinkedIn}}
            \\end{{center}}
            
            \\vspace{{0.5cm}}
            \\hrule
            \\vspace{{0.5cm}}
            
            % --- RECIPIENT & DATE ---
            \\begin{{flushright}}
            \\today
            \\end{{flushright}}
            
            \\noindent
            \\textbf{{Hiring Manager}} \\\\
            \\textbf{{ [COMPANY_NAME] }}
            
            \\vspace{{1cm}}
            
            \\noindent \\textbf{{Re: Application for [JOB_TITLE] Position}}
            
            \\vspace{{0.5cm}}
            
            % --- BODY ---
            Dear Hiring Manager,
            
            [WRITE THE COVER LETTER BODY HERE - KEEP IT CONCISE AND STUDENT-FOCUSED]
            
            \\vspace{{1cm}}
            
            % --- SIGNATURE ---
            \\noindent Sincerely,
            
            \\vspace{{0.5cm}}
            
            \\noindent [CANDIDATE_NAME]
            
            \\end{{document}}
            ========================
            
            INPUT DATA:
            JD: {jd}
            Resume: {resume}
            """
        )