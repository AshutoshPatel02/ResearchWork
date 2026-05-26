with open(r'c:\Users\ashut\Documents\Research_Work\Stage_3_Report\main.tex', 'r', encoding='utf-8') as f:
    content = f.read()

old = (
    "\\begin{center}\n"
    "\\includegraphics[height=2cm]{logo}\\\\[4mm]\n"
    "{\\large \\textbf{Dr B R AMBEDKAR NATIONAL INSTITUTE OF TECHNOLOGY}}\\\\\n"
    "{\\large \\textbf{JALANDHAR -- 144008}}\\\\\n"
    "{\\large DEPARTMENT OF COMPUTER SCIENCE AND ENGINEERING}\n"
    "\\end{center}"
)

new = (
    "\\noindent\n"
    "\\begin{minipage}[c]{0.2\\textwidth}\n"
    "\\includegraphics[width=\\linewidth]{logo}\n"
    "\\end{minipage}\n"
    "\\hfill\n"
    "\\begin{minipage}[c]{0.75\\textwidth}\n"
    "\\centering\n"
    "{\\large \\textbf{Dr B R AMBEDKAR NATIONAL INSTITUTE OF TECHNOLOGY}}\\\\[2mm]\n"
    "{\\large \\textbf{JALANDHAR -- 144008}}\\\\[2mm]\n"
    "{\\large DEPARTMENT OF COMPUTER SCIENCE AND ENGINEERING}\n"
    "\\end{minipage}"
)

if old in content:
    content = content.replace(old, new, 1)
    with open(r'c:\Users\ashut\Documents\Research_Work\Stage_3_Report\main.tex', 'w', encoding='utf-8') as f:
        f.write(content)
    print("SUCCESS: Logo moved to left side.")
else:
    print("FAILED: still not found")
    # show surrounding
    idx = content.find("includegraphics[height=2cm]")
    if idx >= 0:
        print(repr(content[idx-50:idx+200]))
