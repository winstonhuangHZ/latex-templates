%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
%% Statement of Purpose Template
%% Author – Aravind Vasudevan
%% Email  – aravind_vasudevan@outlook.com
%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%

\NeedsTeXFormat{LaTeX2e}
\ProvidesClass{sop-portable}[2026/12/16 Portable adaptation of Statement of Purpose]


\RequirePackage{xcolor}

%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
%% Options [color, font]
%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%

\definecolor{headingcolor}{HTML}{4d7ea8}
\definecolor{margincolor}{HTML}{2e4b64}

\newcommand\headingcolor{}
\newcommand\margincolor{}

\DeclareOption{color}{
    \renewcommand\headingcolor{\color{headingcolor}}
    \renewcommand\margincolor{\color{margincolor}}
    \AtEndOfClass{\RequirePackage{titlesec}}
    \AtBeginDocument{\titleformat*{\section}{\fontsize{14}{15}\selectfont\color{headingcolor}}}
}

\DeclareOption*{\PassOptionsToClass{\CurrentOption}{article}}
\ProcessOptions\relax
\LoadClass[12pt,a4paper]{article}
\RequirePackage[a4paper, margin=0.6in]{geometry}
\RequirePackage[hidelinks, pdfusetitle]{hyperref}
\RequirePackage{iftex,setspace}
\ifPDFTeX
    \RequirePackage[T1]{fontenc}
    \RequirePackage{lmodern}
\else
    \RequirePackage{fontspec}
    \setmainfont[SmallCapsFont=lmromancaps10-regular.otf]{Latin Modern Roman}
    \setsansfont{Latin Modern Sans}
    \setmonofont{Latin Modern Mono}
\fi



%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
%% Make Title
%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%

\renewcommand\author[2]{
    \gdef\@author{\href{#1}{#2}}
    \hypersetup{pdftitle={\@title},pdfauthor={#2}}
}
\newcommand\email[1]{\gdef\email{\href{mailto:#1}{#1}}}
\renewcommand{\maketitle}{
  \begin{center}
    {\headingcolor \Huge \scshape \@title}
    {\margincolor \rule{\linewidth}{0.5mm}}
    {\normalsize \headingcolor \@author \hfill \email}
  \end{center}
}

%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
%% Font / Paragraph Styling
%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%

\setlength\parindent{0pt}
\onehalfspacing
