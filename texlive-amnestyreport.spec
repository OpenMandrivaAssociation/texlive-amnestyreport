%global tl_name amnestyreport
%global tl_revision 69439

Name:		texlive-%{tl_name}
Epoch:		1
Version:	1.2
Release:	%{tl_revision}.1
Summary:	A LaTeX class for Amnesty International
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/macros/latex/contrib/amnestyreport
License:	lppl1.3
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/amnestyreport.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/amnestyreport.doc.r%{tl_revision}.tar.xz
Source2:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/amnestyreport.source.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
BuildRequires:	texlive-tlpkg
%texlive_base_requires
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
This package provides a class for Amnesty International reports
according to guidelines at https://brandhub.amnesty.org/.

