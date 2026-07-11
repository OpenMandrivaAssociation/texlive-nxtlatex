%global tl_name nxtlatex
%global tl_revision 79618

Name:		texlive-%{tl_name}
Epoch:		1
Version:	1.2
Release:	%{tl_revision}.1
Summary:	Classes and themes for faculty NXT (Reutlingen University)
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/macros/latex/contrib/nxtlatex
License:	lppl1.3c ofl
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/nxtlatex.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/nxtlatex.doc.r%{tl_revision}.tar.xz
Source2:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/nxtlatex.source.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
This bundle provides LaTeX tools for the faculty NXT Nachhaltigkeit und
Technologie (Sustainability and Technology) at Reutlingen University,
Germany. It comprises three components: a thesis class (nxtthesis) based
on KOMA-Script scrreprt; a letter class option (nxtbrief) for KOMA-
Script scrlttr2; and a Beamer presentation theme (beamerthemeNXT) in
16:9 format with configurable header and footer graphics. An OpenType
font (NXT_Logo.otf, OFL 1.1) encodes the NXT logo as a typographic
glyph. All components can be adapted for use at other institutions.

