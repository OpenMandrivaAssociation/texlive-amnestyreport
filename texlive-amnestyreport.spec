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
Requires(pre):	texlive-tlpkg
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
This package provides a class for Amnesty International reports
according to guidelines at https://brandhub.amnesty.org/.

%prep
%setup -q -c -a1 -a2
rm -rf tlpkg
if [ -d RELOC ]; then
	cp -a RELOC/. .
	rm -rf RELOC
fi

%build

%install
mkdir -p %{buildroot}%{_datadir}/texmf-dist
# Flat tlnet layout: tex/ doc/ source/ fonts/ ... -> texmf-dist/
if [ -d texmf-dist ]; then
	cp -a texmf-dist/. %{buildroot}%{_datadir}/texmf-dist/
elif [ -d texmf ]; then
	mkdir -p %{buildroot}%{_datadir}/texmf
	cp -a texmf/. %{buildroot}%{_datadir}/texmf/
else
	for d in * .[!.]* ..?*; do
		[ -e "$d" ] || continue
		case "$d" in tlpkg|RELOC) continue ;; esac
		cp -a "$d" %{buildroot}%{_datadir}/texmf-dist/
	done
fi
rm -rf %{buildroot}%{_datadir}/texmf-dist/tlpkg

%files
%dir %{_datadir}/texmf-dist
%dir %{_datadir}/texmf-dist/doc
%dir %{_datadir}/texmf-dist/source
%dir %{_datadir}/texmf-dist/tex
%dir %{_datadir}/texmf-dist/doc/latex
%dir %{_datadir}/texmf-dist/source/latex
%dir %{_datadir}/texmf-dist/tex/latex
%dir %{_datadir}/texmf-dist/doc/latex/amnestyreport
%dir %{_datadir}/texmf-dist/source/latex/amnestyreport
%dir %{_datadir}/texmf-dist/tex/latex/amnestyreport
%doc %{_datadir}/texmf-dist/doc/latex/amnestyreport/BoschFragment.png
%doc %{_datadir}/texmf-dist/doc/latex/amnestyreport/README
%doc %{_datadir}/texmf-dist/doc/latex/amnestyreport/amnestyreport.pdf
%doc %{_datadir}/texmf-dist/doc/latex/amnestyreport/amnestytemplate.tex
%doc %{_datadir}/texmf-dist/doc/latex/amnestyreport/examplereferences.bib
%doc %{_datadir}/texmf-dist/doc/latex/amnestyreport/sample.Rmd
%doc %{_datadir}/texmf-dist/doc/latex/amnestyreport/sample.pdf
%doc %{_datadir}/texmf-dist/doc/latex/amnestyreport/sample.tex
%doc %{_datadir}/texmf-dist/source/latex/amnestyreport/Makefile
%doc %{_datadir}/texmf-dist/source/latex/amnestyreport/amnestyreport.dtx
%doc %{_datadir}/texmf-dist/source/latex/amnestyreport/amnestyreport.ins
%{_datadir}/texmf-dist/tex/latex/amnestyreport/amnestyreport.cls
