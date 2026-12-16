% ------------------------------------------------------------------------------
% ZhThesis: A modern LaTeX template for Chinese academic theses
%
% A customizable LaTeX thesis template collection for Chinese universities
%
% Originally created and maintained by:
%   Yixuan Huang
%
% Repository:
%   https://github.com/yixnhuang/zhthesis
%
% Copyright (c) 2026 Yixuan Huang
%
% Distributed under the LaTeX Project Public License, version 1.3c or later.
% This work has the LPPL maintenance status "maintained".
% The Current Maintainer of this work is Yixuan Huang.
% See LICENSE for the complete terms.
%
% Contact:
%   The most recent contact information can be found at:
%   https://yixuanhuang.com
%
%   English email communication is preferred.
% ------------------------------------------------------------------------------
%
% File organisation
%   1.  Class identification
%   2.  Localised strings
%   3.  Class options
%   4.  Engine and base class
%   5.  Fonts
%   6.  Packages
%   7.  Page geometry
%   8.  Typography
%   9.  PDF metadata and links
%   10. Title page and declarations
%   11. Abstract, acknowledgement and quotation environments
%   12. Table of contents
%   13. Page styles
%   14. Sectioning
%   15. Footnotes
%   16. Appendices
%   17. User-facing metadata commands
%   18. Bibliography
%   19. Theorem environments
%
% Internal names use the `zhthesis@' prefix:
%   \zhthesis@cap@...     localised strings
%   \zhthesis@opt@...     option switches
%   \zhthesis@tokens@...  metadata set by the user
%   \zhthesis@len@...     internal lengths
% ------------------------------------------------------------------------------

% ------------------------------------------------------------------------------
% 1. Class identification
% ------------------------------------------------------------------------------

\NeedsTeXFormat{LaTeX2e}[1999/12/01]

\ProvidesClass{zhthesis}
  [2026/08/30 v1.2 Unofficial Chinese University Thesis Class]

% ------------------------------------------------------------------------------
% 2. Localised strings
%
% Every visible string produced by this class is defined here, so that adapting
% the class to another institution's wording does not require touching the
% layout code below.
% ------------------------------------------------------------------------------

\newcommand*{\zhthesis@cap@zhabstractname}{摘~~要}
\newcommand*{\zhthesis@cap@enabstractname}{Abstract}
\newcommand*{\zhthesis@cap@keywordsname}{关键词}
\newcommand*{\zhthesis@cap@enkeywordsname}{Key Words}
\newcommand*{\zhthesis@cap@contentsname}{目~~录}
\newcommand*{\zhthesis@cap@listfigurename}{插图清单}
\newcommand*{\zhthesis@cap@listtablename}{附表清单}
\newcommand*{\zhthesis@cap@refname}{参考文献}
\newcommand*{\zhthesis@cap@indexname}{索引}
\newcommand*{\zhthesis@cap@figurename}{图}
\newcommand*{\zhthesis@cap@tablename}{表}
\newcommand*{\zhthesis@cap@appendixname}{附}
\newcommand*{\zhthesis@cap@acknowledgement}{致~~谢}
\newcommand*{\zhthesis@cap@algorithmname}{算法}

\newcommand*{\zhthesis@cap@conjecture}{猜想}
\newcommand*{\zhthesis@cap@proposition}{命题}
\newcommand*{\zhthesis@cap@problem}{问题}
\newcommand*{\zhthesis@cap@assumption}{假设}
\newcommand*{\zhthesis@cap@definition}{定义}
\newcommand*{\zhthesis@cap@axiom}{公理}
\newcommand*{\zhthesis@cap@lemma}{引理}
\newcommand*{\zhthesis@cap@theorem}{定理}
\newcommand*{\zhthesis@cap@principle}{定律}
\newcommand*{\zhthesis@cap@conclusion}{结论}
\newcommand*{\zhthesis@cap@corollary}{推论}
\newcommand*{\zhthesis@cap@example}{例}
\newcommand*{\zhthesis@cap@solution}{解}
\newcommand*{\zhthesis@cap@proof}{证明}
\newcommand*{\zhthesis@cap@property}{性质}
\newcommand*{\zhthesis@cap@remark}{注解}

% Cover page labels.
\newcommand*{\zhthesis@cap@schoollabel}{学院（系）：}
\newcommand*{\zhthesis@cap@classlabel}{专业班级：}
\newcommand*{\zhthesis@cap@authorlabel}{学生姓名：}
\newcommand*{\zhthesis@cap@supervisorlabel}{指导教师：}
\newcommand*{\zhthesis@cap@coverbookmark}{封面}

% ------------------------------------------------------------------------------
% 3. Class options
%
%   minimal      load only what is needed for text and bibliography
%   nobib        do not load biblatex at all
%   heitipatch   force a CJK main font whose bold and italic faces are Hei/Kai
%   noextrafonts deprecated, kept so that old documents still compile
%
% Any other option is passed on to ctexart.
% ------------------------------------------------------------------------------

\newif\ifzhthesis@opt@minimal\zhthesis@opt@minimalfalse
\newif\ifzhthesis@opt@nobib\zhthesis@opt@nobibfalse
\newif\ifzhthesis@opt@heitipatch\zhthesis@opt@heitipatchfalse

\DeclareOption{minimal}{\zhthesis@opt@minimaltrue}
\DeclareOption{nobib}{\zhthesis@opt@nobibtrue}
\DeclareOption{heitipatch}{\zhthesis@opt@heitipatchtrue}

\DeclareOption{noextrafonts}{%
  \ClassWarning{zhthesis}{%
    The `noextrafonts' option is deprecated and can now be detected
    automatically%
  }%
}

\DeclareOption*{%
  \PassOptionsToClass{\CurrentOption}{ctexart}%
}

\ProcessOptions\relax

% `minimal' implies `nobib'.
\ifzhthesis@opt@minimal
  \zhthesis@opt@nobibtrue
\fi

% ------------------------------------------------------------------------------
% 4. Engine and base class
% ------------------------------------------------------------------------------

\RequirePackage{iftex}
\RequireXeTeX

\PassOptionsToPackage{quiet}{xeCJK}

\LoadClass[a4paper,12pt]{ctexart}

% ------------------------------------------------------------------------------
% 5. Fonts
%
% The Latin fonts are the ones most Chinese universities ask for, but they are
% not installed on Overleaf or on a typical Linux box. Each one therefore falls
% back to a metrically compatible free substitute instead of aborting the run.
% ------------------------------------------------------------------------------

\RequirePackage{fontspec}

\IfFontExistsTF{Times New Roman}{%
  \setmainfont{Times New Roman}%
}{%
  \ClassWarning{zhthesis}{%
    Font `Times New Roman' was not found; falling back to `TeX Gyre Termes'%
  }%
  \setmainfont{TeX Gyre Termes}%
}

\IfFontExistsTF{Arial}{%
  \setsansfont{Arial}%
}{%
  \ClassWarning{zhthesis}{%
    Font `Arial' was not found; falling back to `TeX Gyre Heros'%
  }%
  \setsansfont{TeX Gyre Heros}%
}

% \zhongsong is used on the cover page and for the cover labels.
\IfFontExistsTF{STZhongsong}{%
  \providecommand{\zhongsong}{\CJKfontspec{STZhongsong}}%
}{%
  \IfFontExistsTF{STZhongsong.ttf}{%
    \providecommand{\zhongsong}{\CJKfontspec{STZhongsong.ttf}}%
  }{%
    \ClassWarning{zhthesis}{%
      Font `STZhongsong' was not found. Install it to meet formatting
      requirements%
    }%
    \providecommand{\zhongsong}{\songti}%
  }%
}

% With `heitipatch', bold CJK text is set in Hei and italic CJK text in Kai,
% which is what most Chinese thesis regulations expect.
\ifzhthesis@opt@heitipatch
  \IfFontExistsTF{SimSun}{%
    \setCJKmainfont{SimSun}[BoldFont={SimHei},ItalicFont={SimKai}]%
  }{%
    \setCJKmainfont{FandolSong}[BoldFont={FandolHei},ItalicFont={FandolKai}]%
  }
\fi

% ------------------------------------------------------------------------------
% 6. Packages
%
% Packages outside the `minimal' guard are needed by the class itself; the ones
% inside it are conveniences for the document body.
% ------------------------------------------------------------------------------

\RequirePackage{amsmath,amsfonts}
\RequirePackage[includeheadfoot]{geometry}
\RequirePackage[indentafter]{titlesec}
\RequirePackage{fancyhdr}
\RequirePackage{titletoc}

\ifzhthesis@opt@nobib\else
  \RequirePackage[
    backend=biber,
    style=gb7714-2015
  ]{biblatex}
\fi

\ifzhthesis@opt@minimal\else
  \RequirePackage{amssymb}
  \RequirePackage{bm}
  \RequirePackage{enumitem}

  \setlist[1]{%
    parsep=0ex,
    topsep=1ex,
    itemsep=0ex%
  }

  \RequirePackage{xcolor}
  \RequirePackage{graphicx}
  \RequirePackage{array,longtable,booktabs}
  \RequirePackage{multirow,bigstrut,bigdelim}
  \RequirePackage{caption,subcaption}

  \captionsetup{labelsep=quad}
  \captionsetup[figure]{skip={5pt plus 2pt minus 1pt}}

  \RequirePackage{cprotect}
  \RequirePackage{listings}
\fi

% hyperref is loaded before algorithm2e on purpose: algorithm2e patches its own
% cross-references and has to see hyperref first.
\RequirePackage{hyperref}
\RequirePackage{overpic}
\RequirePackage[ruled,vlined]{algorithm2e}

\renewcommand{\algorithmcfname}{\zhthesis@cap@algorithmname}

% ------------------------------------------------------------------------------
% 7. Page geometry
% ------------------------------------------------------------------------------

\geometry{
  top=2.5cm,
  bottom=2cm,
  left=2.5cm,
  right=2cm,
  headheight=13pt,
  headsep=0.1cm,
  footskip=0.51cm
}

% ------------------------------------------------------------------------------
% 8. Typography
% ------------------------------------------------------------------------------

\widowpenalty=10000
\clubpenalty=10000

% The size arguments reproduce the 12pt defaults of the standard classes; the
% leading a reader actually sees is this value multiplied by the line spread
% ctex sets for Chinese text. Change 14.5 here, not \baselineskip elsewhere:
% assigning to \baselineskip in the preamble has no effect, because every font
% switch resets it.
\renewcommand\normalsize{%
  \@setfontsize\normalsize\@xiipt{14.5}%
  \abovedisplayskip 6\p@ \@plus2\p@ \@minus4\p@
  \abovedisplayshortskip \z@ \@plus3\p@
  \belowdisplayshortskip 7\p@ \@plus3\p@ \@minus4\p@
  \belowdisplayskip \abovedisplayskip
  \let\@listi\@listI
}

\titlespacing*{\section}{0pt}{0.5\baselineskip}{0.5\baselineskip}
\titlespacing*{\subsection}{0pt}{0.5\baselineskip}{0.5\baselineskip}
\titlespacing*{\subsubsection}{0pt}{0.5\baselineskip}{0.5\baselineskip}

% ------------------------------------------------------------------------------
% 9. PDF metadata and links
%
% Title, author and keywords are filled in by \title, \author and \keywords, so
% that the metadata of a compiled thesis describes the thesis and not the
% template.
% ------------------------------------------------------------------------------

% `allcolors' has no effect unless `colorlinks' is also set. Without it,
% hyperref falls back to drawing a coloured annotation border around every
% cross-reference: invisible in print, but visible on screen and in any
% rasterised preview. `hidelinks' is the default here because a thesis is
% printed and submitted, and black body text is the usual requirement. For
% coloured links instead, replace `hidelinks' with `colorlinks=true,
% allcolors=blue'.
\hypersetup{
  pdfstartview=FitH,
  CJKbookmarks=true,
  bookmarksnumbered=true,
  bookmarksopen=true,
  hidelinks,
  pdfproducer={XeLaTeX},
  pdfcreator={ZhThesis}
}

% ------------------------------------------------------------------------------
% 10. Title page and declarations
% ------------------------------------------------------------------------------

\newlength{\zhthesis@len@declindent}

\renewcommand{\maketitle}{\par
  \begingroup
  \newpage
  \global\@topnum\z@
  \pdfbookmark[1]{\zhthesis@cap@coverbookmark}{anchor}%
  \@maketitle
  \endgroup
  \global\let\thanks\relax
  \global\let\maketitle\relax
  \global\let\@maketitle\relax
  \global\let\@thanks\@empty
  \global\let\@author\@empty
  \global\let\@date\@empty
  \global\let\@title\@empty
  \global\let\title\relax
  \global\let\author\relax
  \global\let\date\relax
  \global\let\and\relax
}

\renewcommand{\@maketitle}{%
  \smallskip
  \begin{center}
    \vspace*{2.2cm}
    {\zihao{1}\zhongsong \zhthesis@tokens@titlename} \\
    \vspace*{3.3cm}
    {\zihao{2}\bfseries \zhthesis@tokens@title} \\
    \vspace*{5.5cm}
    \zhongsong
    \begin{tabular}{cc}
      \zihao{-2}\zhthesis@cap@schoollabel &
      \underline{\makebox[7cm][c]{\zihao{-2}\zhthesis@tokens@school}} \\
      \\
      \zihao{-2}\zhthesis@cap@classlabel &
      \underline{\makebox[7cm][c]{\zihao{-2}\zhthesis@tokens@class}} \\
      \\
      \zihao{-2}\zhthesis@cap@authorlabel &
      \underline{\makebox[7cm][c]{\zihao{-2}\zhthesis@tokens@author}} \\
      \\
      \zihao{-2}\zhthesis@cap@supervisorlabel &
      \underline{\makebox[7cm][c]{\zihao{-2}\zhthesis@tokens@supervisor}} \\
      \\
    \end{tabular}
  \end{center}
  %
  \thispagestyle{empty}
  \clearpage
  %
  % Originality statement and copyright authorisation. The wording below is the
  % common form; replace it with your own institution's text if it differs.
  %
  \section*{学位论文原创性声明}

  本人郑重声明：所呈交的论文是本人在导师的指导下独立进行研究所取得的研
  究成果。除了文中特别加以标注引用的内容外，本论文不包括任何其他个人或集体
  已经发表或撰写的成果作品。本人完全意识到本声明的法律后果由本人承担。\\

  \par
  \hfill 作者签名：\hspace{9em}~\par
  \hfill 年 \;\;\; 月 \;\;\; 日\hspace{8em}~

  \vspace{2.5cm}

  \section*{学位论文版权使用授权书}

  本学位论文作者完全了解学校有关保障、使用学位论文的规定，同意学校保留
  并向有关学位论文管理部门或机构送交论文的复印件和电子版，允许论文被查阅和
  借阅。本人授权省级优秀学士论文评选机构将本学位论文的全部或部分内容编入有
  关数据进行检索，可以采用影印、缩印或扫描等复制手段保存和汇编本学位论文。

  本学位论文属于1、保密$\square$，在 \;\;\;\; 年解密后适用本授权书 \\

  \settowidth{\zhthesis@len@declindent}{\indent 本学位论文属于}%
  \hspace*{\zhthesis@len@declindent}2、不保密$\square$\;\;。\\

  \hspace*{\zhthesis@len@declindent}%
  （请在以上相应方框内打“$\surd$”）\\

  \par
  \hfill 作者签名： \hspace{9ex} 年 \hspace{3ex} 月 \hspace{4ex} 日\par
  \hfill 导师签名： \hspace{9ex} 年 \hspace{3ex} 月 \hspace{4ex} 日\\

  \thispagestyle{empty}
  \clearpage
}

% ------------------------------------------------------------------------------
% 11. Abstract, acknowledgement and quotation environments
% ------------------------------------------------------------------------------

\renewenvironment{abstract}{%
  \pdfbookmark[1]{\zhthesis@cap@zhabstractname}{zhabstract}%
  \section*{\zhthesis@cap@zhabstractname}%
  \pagenumbering{Roman}%
  \quotation
  \pagestyle{plain}%
}{%
  \thispagestyle{plain}%
  \endquotation
  \clearpage
}

\newenvironment{enabstract}{%
  \pdfbookmark[1]{\zhthesis@cap@enabstractname}{enabstract}%
  \section*{\zhthesis@cap@enabstractname}%
  \quotation
  \pagestyle{plain}%
}{%
  \thispagestyle{plain}%
  \endquotation
  \clearpage
}

\newenvironment{acknowledgement}{%
  \phantomsection
  \addcontentsline{toc}{section}{\zhthesis@cap@acknowledgement}%
  \section*{\zhthesis@cap@acknowledgement}%
  \quotation
}{%
  \endquotation
}

\renewenvironment{quotation}{%
  \list{}{%
    \listparindent 2em
    \itemindent \listparindent
    \rightmargin\z@
    \leftmargin\z@
    \parsep \z@ \@plus\p@
  }%
  \item\relax
}{%
  \endlist
}

% ------------------------------------------------------------------------------
% 12. Table of contents
% ------------------------------------------------------------------------------

\titlecontents{section}[0pt]{\mdseries}
  {\thecontentslabel\hskip.5em}
  {}
  {\titlerule*[0.5pc]{.}\contentspage}

\titlecontents{subsection}[4ex]{\mdseries}
  {\thecontentslabel\hskip.5em}
  {}
  {\titlerule*[0.5pc]{.}\contentspage}

\titlecontents{subsubsection}[8ex]{\mdseries}
  {\thecontentslabel\hskip.5em}
  {}
  {\titlerule*[0.5pc]{.}\contentspage}

\numberwithin{equation}{section}
\numberwithin{table}{section}
\numberwithin{figure}{section}

% The table of contents also switches the page numbering from Roman front
% matter to Arabic body text, and disables itself afterwards.
\let\zhthesis@tableofcontents\tableofcontents

\renewcommand{\tableofcontents}{%
  \clearpage
  \begingroup
  \pagestyle{plain}%
  \pdfbookmark[1]{\zhthesis@cap@contentsname}{contents}%
  \zhthesis@tableofcontents
  \endgroup
  \thispagestyle{plain}%
  \clearpage
  \pagenumbering{arabic}%
  \let\zhthesis@tableofcontents\relax
}

% ------------------------------------------------------------------------------
% 13. Page styles
% ------------------------------------------------------------------------------

\pagestyle{fancy}

\fancyhf{}
\fancyhead[C]{\zihao{5}\zhthesis@tokens@titlename}
\fancyfoot[C]{\zihao{5}\thepage}

\renewcommand{\headrulewidth}{0.65pt}

\fancypagestyle{plain}{%
  \fancyhf{}%
  \fancyfoot[C]{\zihao{5}\thepage}%
  \renewcommand{\headrulewidth}{0pt}%
}

% ------------------------------------------------------------------------------
% 14. Sectioning
%
% \section is the chapter level of this class: it is numbered 第 N 章 and set
% centred, so a thesis chapter is written as \section{...}.
% ------------------------------------------------------------------------------

\setcounter{secnumdepth}{3}

\ctexset{
  section = {
    format = \centering\bfseries\zihao{-2},
    numberformat = \mdseries\sffamily,
    name = {第, 章},
  },
  subsection = {
    format = \bfseries\zihao{3},
    numberformat = \mdseries\sffamily,
  },
  subsubsection = {
    format = \bfseries\zihao{4},
    numberformat = \mdseries\sffamily,
  },
  appendix = {
    name = 附录,
  }
}

% ------------------------------------------------------------------------------
% 15. Footnotes
%
% Chinese theses number footnotes with circled digits, restarting on each page.
% ------------------------------------------------------------------------------

\RequirePackage{pifont}
\RequirePackage[symbol*,stable]{footmisc}

\DefineFNsymbols{circled}{%
  {\ding{192}}
  {\ding{193}}
  {\ding{194}}
  {\ding{195}}
  {\ding{196}}
  {\ding{197}}
  {\ding{198}}
  {\ding{199}}
  {\ding{200}}
  {\ding{201}}
}

\setfnsymbol{circled}

% ------------------------------------------------------------------------------
% 16. Appendices
% ------------------------------------------------------------------------------

\let\zhthesis@appendix\appendix

\renewcommand\appendix{\par
  \zhthesis@appendix
  \gdef\thesubsection{\appendixname\Alph{section}\@arabic\c@subsection}%
  \gdef\thesubsubsection{%
    \appendixname\Alph{section}\arabic{subsection}.\@arabic\c@subsubsection
  }%
  \renewcommand\thefigure{\Alph{section}\arabic{figure}}%
  \renewcommand\thetable{\Alph{section}\arabic{table}}%
  \renewcommand\theequation{A\arabic{equation}}%
  \let\zhthesis@appendix\relax
}

% ------------------------------------------------------------------------------
% 17. User-facing metadata commands
% ------------------------------------------------------------------------------

\newcommand*\zhthesis@tokens@titlename{}
\newcommand*\zhthesis@tokens@title{}
\newcommand*\zhthesis@tokens@school{}
\newcommand*\zhthesis@tokens@class{}
\newcommand*\zhthesis@tokens@author{}
\newcommand*\zhthesis@tokens@supervisor{}

% \titlename{...}   the university banner on the cover and in the header
\newcommand*\titlename[1]{%
  \renewcommand{\zhthesis@tokens@titlename}{#1}%
}

% \title{...}       the thesis title; also written to the PDF metadata
\renewcommand*\title[1]{%
  \renewcommand{\zhthesis@tokens@title}{#1}%
  \hypersetup{pdftitle={#1}}%
}

\newcommand*\school[1]{%
  \renewcommand{\zhthesis@tokens@school}{#1}%
}

\newcommand*\class[1]{%
  \renewcommand{\zhthesis@tokens@class}{#1}%
}

\renewcommand*\author[1]{%
  \renewcommand{\zhthesis@tokens@author}{#1}%
  \hypersetup{pdfauthor={#1}}%
}

\newcommand*\supervisor[1]{%
  \renewcommand{\zhthesis@tokens@supervisor}{#1}%
}

% Keyword lines, used at the end of the two abstracts.
\newcommand\keywords[1]{%
  \vspace{\baselineskip}%
  {\noindent\zihao{4}\bfseries\zhthesis@cap@keywordsname：}%
  ~{\zihao{-4} #1}%
  \hypersetup{pdfkeywords={#1}}%
}

\newcommand\enkeywords[1]{%
  \vspace{\baselineskip}%
  % Half-width colon: this line sets English. The full-width form is correct
  % after 关键词 above, and wrong here.
  {\noindent\zihao{4}\bfseries\zhthesis@cap@enkeywordsname:}%
  ~{\zihao{-4} #1}%
}

% Caption and list names, expressed through the localised strings above.
\renewcommand\contentsname{\zhthesis@cap@contentsname}
\renewcommand\listfigurename{\zhthesis@cap@listfigurename}
\renewcommand\listtablename{\zhthesis@cap@listtablename}
\renewcommand\indexname{\zhthesis@cap@indexname}
\renewcommand\figurename{\zhthesis@cap@figurename}
\renewcommand\tablename{\zhthesis@cap@tablename}
\renewcommand\appendixname{\zhthesis@cap@appendixname}

% ------------------------------------------------------------------------------
% 18. Bibliography
% ------------------------------------------------------------------------------

\ifzhthesis@opt@nobib

  % Without biblatex the two bibliography commands still exist, so that a
  % document written for the full class compiles under `nobib' as well.
  \providecommand{\addbibresource}[2][]{%
    \ClassWarning{zhthesis}{%
      Command `\noexpand\addbibresource' requires `biblatex' and is ignored
      under the `nobib' and `minimal' options%
    }%
  }

  \providecommand{\printbibliography}[1][]{%
    \ClassWarning{zhthesis}{%
      Command `\noexpand\printbibliography' requires `biblatex' and is ignored
      under the `nobib' and `minimal' options%
    }%
  }

\else

  \renewcommand{\refname}{\zhthesis@cap@refname}

  \defbibheading{bibliography}[\refname]{%
    \clearpage
    \phantomsection
    \addcontentsline{toc}{section}{\zhthesis@cap@refname}%
    \section*{#1}%
  }

  \renewcommand{\bibfont}{\zihao{5}}

\fi

% ------------------------------------------------------------------------------
% 19. Theorem environments
% ------------------------------------------------------------------------------

\ifzhthesis@opt@minimal\else

  \newtheorem{conjecture}{\zhthesis@cap@conjecture}
  \newtheorem{proposition}{\zhthesis@cap@proposition}
  \newtheorem{problem}{\zhthesis@cap@problem}
  \newtheorem{assumption}{\zhthesis@cap@assumption}
  \newtheorem{definition}{\zhthesis@cap@definition}
  \newtheorem{axiom}{\zhthesis@cap@axiom}
  \newtheorem{lemma}{\zhthesis@cap@lemma}
  \newtheorem{theorem}{\zhthesis@cap@theorem}
  \newtheorem{principle}{\zhthesis@cap@principle}
  \newtheorem{conclusion}{\zhthesis@cap@conclusion}
  \newtheorem{corollary}{\zhthesis@cap@corollary}
  \newtheorem{example}{\zhthesis@cap@example}
  \newtheorem{solution}{\zhthesis@cap@solution}
  \newtheorem{proof}{\zhthesis@cap@proof}
  \newtheorem{property}{\zhthesis@cap@property}
  \newtheorem{remark}{\zhthesis@cap@remark}

\fi

\endinput
