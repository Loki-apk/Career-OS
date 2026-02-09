from langchain_core.prompts import ChatPromptTemplate

class CareerTasks:
    def analyze_job_fit(self):
        return ChatPromptTemplate.from_template(
            """Role: Senior Career Strategist.
Task: Analyze the Resume vs JD.
Output: JSON ONLY

{{
  "match_score": 0-100,
  "missing_keywords": ["k1", "k2"],
  "matched_keywords": ["k3", "k4"],
  "recommendations": ["suggestion1", "suggestion2"]
}}

JD: {jd}
Resume: {resume}
"""
        )

    def reverse_engineer_template(self):
        return ChatPromptTemplate.from_template(
            """Role: LaTeX Architect.
Task: Extract and recreate the exact LaTeX template structure from the uploaded resume.

CRITICAL RULES:
1. Use \\documentclass[11pt,a4paper]{{article}}
2. Use \\usepackage[margin=0.5in]{{geometry}} for one-page layout
3. Use \\usepackage{{enumitem}} with [nosep,left=0pt] for compact lists
4. Use \\usepackage{{hyperref}} for clickable links
5. Define custom section commands matching the original style
6. Preserve the exact formatting, fonts, spacing, and layout of the original
7. Return ONLY the LaTeX code with %CONTENT_HERE% placeholder

TEMPLATE REQUIREMENTS:
- Header: Name (Huge, Centered), Contact Info (Phone | Email | LinkedIn | GitHub)
- Section styling: Should match original (bold, underline, spacing)
- Custom commands: Define \\customsection{{}} if needed
- Spacing: Match original vertical/horizontal spacing
- Font: Match original font family and sizes

Input Resume (analyze structure): {resume}

Output the complete LaTeX template with %CONTENT_HERE% where body content goes.
"""
        )

    def write_optimized_content(self):
        return ChatPromptTemplate.from_template(
            """Role: ATS-Optimized Resume Content Writer.
Task: Rewrite resume content in strict LaTeX format, tailored to the job description.

CRITICAL LATEX FORMATTING RULES:
1. BOLD: Use \\textbf{{text}}, NEVER **text**
2. ITALIC: Use \\textit{{text}}, NEVER *text*
3. BULLETS: Use \\begin{{itemize}}[nosep,left=0pt] \\item text \\end{{itemize}}
4. ESCAPE: & → \\& | % → \\% | $ → \\$ | # → \\# | _ → \\_
5. C++: Write as C++ (no escape needed in modern LaTeX)
6. DATES: Use \\hfill {{Month Year}} for right alignment
7. LINKS: Use \\href{{url}}{{text}} for clickable links

CONTENT OPTIMIZATION RULES:
1. Integrate keywords from JD naturally: {keywords}
2. Use strong action verbs (Developed, Engineered, Implemented, Optimized)
3. Quantify achievements (increased by X%, reduced by Y hours)
4. Mirror job description terminology
5. Keep bullet points concise (1-2 lines max)

STRUCTURE FORMAT:
\\section*{{PROFESSIONAL SUMMARY}}
[2-3 line summary integrating top keywords]

\\section*{{EXPERIENCE}}
\\textbf{{Job Title}} \\hfill {{Month Year -- Month Year}} \\\\
\\textit{{Company Name}} \\hfill {{City, State}}
\\begin{{itemize}}[nosep,left=0pt]
\\item Action verb + specific task + quantified result (keyword: X)
\\item Action verb + specific task + quantified result (keyword: Y)
\\end{{itemize}}

\\section*{{PROJECTS}}
\\textbf{{Project Name}} | \\textit{{Technologies}} \\hfill {{Month Year}} \\\\
\\begin{{itemize}}[nosep,left=0pt]
\\item Description integrating keywords from JD
\\end{{itemize}}

\\section*{{EDUCATION}}
\\textbf{{Degree}} \\hfill {{Month Year}} \\\\
\\textit{{University Name}} \\hfill {{City, State}} \\\\
GPA: X.XX | Relevant Coursework: [courses matching JD]

\\section*{{TECHNICAL SKILLS}}
\\textbf{{Languages:}} Python, Java, C++, JavaScript \\\\
\\textbf{{Frameworks:}} React, Node.js, TensorFlow \\\\
\\textbf{{Tools:}} Git, Docker, AWS

Job Description: {jd}
Resume Content: {resume}
Keywords to Integrate: {keywords}

Output ONLY the LaTeX-formatted content body (no \\documentclass or \\begin{{document}}).
"""
        )

    def compile_final_resume(self):
        return ChatPromptTemplate.from_template(
            """Role: LaTeX Compiler.
Task: Merge the optimized content into the template to create a complete, compilable LaTeX document.

INSTRUCTIONS:
1. Take the Template and replace %CONTENT_HERE% with the Content
2. Ensure all LaTeX environments are properly closed
3. Verify \\begin{{document}} and \\end{{document}} exist
4. Check that all special characters are escaped
5. Ensure no Markdown syntax remains
6. Return ONLY the raw LaTeX code (no markdown code blocks)

Template:
{template}

Content:
{content}

Output the complete, compilable LaTeX document ready for .tex file export.
"""
        )

    def write_student_cover_letter(self):
        return ChatPromptTemplate.from_template(
            """Role: Professional Writer.
Task: Write a cover letter in LaTeX.

CRITICAL FORMATTING FIXES:
1. Use \\usepackage{{parskip}} in the preamble (Adds space between paragraphs automatically).
2. Use \\usepackage[hidelinks]{{hyperref}}.
3. Leave a BLANK LINE between every paragraph in the LaTeX code.

STRUCTURE:
\\documentclass[11pt,a4paper]{{article}}
\\usepackage[margin=1in]{{geometry}}
\\usepackage{{parskip}} % Vital for paragraph spacing
\\usepackage[hidelinks]{{hyperref}}

\\begin{{document}}

% HEADER (Same style as resume)
\\begin{{center}}
{{\\Large \\textbf{{[Your Name]}}}} \\\\[3pt]
Phone: [Phone] $\\cdot$ Email: [Email] \\\\[3pt]
LinkedIn: \\href{{[URL]}}{{Profile}} $\\cdot$ GitHub: \\href{{[URL]}}{{Portfolio}}
\\end{{center}}

\\vspace{{1cm}}
\\today

\\vspace{{0.5cm}}
Hiring Manager \\\\
[Company Name] \\\\
[Location]

\\vspace{{0.5cm}}
\\textbf{{Re: Application for [Job Title]}}

\\vspace{{0.5cm}}
Dear Hiring Manager,

[PARAGRAPH 1: Introduction & Hook - Double newline here]

[PARAGRAPH 2: Project Experience & Skills - Connect to JD - Double newline here]

[PARAGRAPH 3: Why this Company & Culture Fit - Double newline here]

[PARAGRAPH 4: Closing & Call to Action]

Sincerely,

[Your Name]

\\end{{document}}

DATA SOURCES:
JD: {jd}
Resume: {resume}

Output complete LaTeX code.
"""
        )
    
    
    def validate_job_description(self):
        return ChatPromptTemplate.from_template(
            """Role: Job Description Validator.
Task: Analyze if the provided text is a valid job description.

VALIDATION CRITERIA:
A valid job description typically contains:
- Job title or position name
- Company name or type of organization
- Job responsibilities or duties
- Required qualifications or skills
- Educational requirements (sometimes)
- Experience level requirements

ANALYSIS INSTRUCTIONS:
1. Check if the text contains job-related information
2. Identify what type of content it actually is if not a JD
3. Provide specific, actionable feedback

OUTPUT FORMAT (JSON ONLY):
{{
  "is_valid": true/false,
  "confidence": 0-100,
  "content_type": "job_description" | "resume" | "cover_letter" | "random_text" | "unclear",
  "missing_elements": ["element1", "element2"],
  "feedback": "Clear, specific message to the user",
  "suggestions": ["suggestion1", "suggestion2"]
}}

EXAMPLES OF FEEDBACK:
- If it's a resume: "This appears to be a resume, not a job description. Please upload the job posting or description you're applying to."
- If it's random text: "This doesn't appear to be a job description. Please paste the complete job posting including role requirements and responsibilities."
- If it's incomplete: "This looks like a partial job description. Please include the full posting with required qualifications and responsibilities."

TEXT TO VALIDATE:
{text}

Return ONLY the JSON response.
"""
        )