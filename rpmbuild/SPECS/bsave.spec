Name:           bsave
Version:        1.0
Release:        1%{?dist}
Summary:        Protect files from deletion via chattr lock/unlock

License:        MIT
URL:            https://github.com/zgorov41-design/bsave
BuildArch:      noarch
Requires:       e2fsprogs , sudo , lsatt , chattr

%description
Simple wrapper around chattr +i / -i to lock and unlock
files and directories against accidental rm -rf.

%prep

%build

%install
install -Dm755 %{_sourcedir}/bsave.sh %{buildroot}/usr/local/bin/bsave

%files
%{_prefix}/local/bin/bsave

%changelog
* Mon Nov 30 2026 zgoro <zgoro@gmail.com> - 1.0-1
- Initial packag
