Name:           mbp132-support
Version:        0.9.0
Release:        0.1.rc1%{?dist}
Summary:        Guided Fedora hardware trial and recovery for MacBookPro13,2
License:        MIT
URL:            https://github.com/joshuaypdx/macbook-t1-support
Source0:        %{name}-%{version}.tar.gz
ExclusiveArch:  x86_64
BuildArch:      noarch
BuildRequires:  python3
Requires:       fedora-release-common = 45
Requires:       kernel-core(x86-64) = 7.3.7-300.fc45
Requires:       kernel-modules(x86-64) = 7.3.7-300.fc45
Requires:       kernel-modules-core(x86-64) = 7.3.7-300.fc45
Requires:       kernel-modules-extra(x86-64) = 7.3.7-300.fc45
Requires:       bash coreutils sudo mokutil pciutils usbutils iw alsa-utils
Requires:       grub2-tools grub2-tools-minimal grub2-tools-extra dracut kmod
Requires:       util-linux util-linux-core systemd NetworkManager dnf5
Requires:       grep sed gawk findutils gzip rpm tar
Requires:       kernel-devel-matched akmods gcc make git elfutils-libelf-devel
Requires:       openssl-devel dwarves binutils rpm-build kmodtool redhat-rpm-config
Requires:       cpio xz zstd brcmfmac-firmware


%description
Automatically rebuild verified, kernel-specific boot images for the 2016 T1 MacBook Pro.
Keep an attended trial after verification or recover using the stock entry.
Installing the utility alone does not apply the hardware profile.

%prep
%setup -q

%build

%install
mkdir -p %{buildroot}/etc/dnf/protected.d
install -Dm0755 mbp132-support %{buildroot}%{_bindir}/mbp132-support
install -Dm0755 hardware %{buildroot}%{_libexecdir}/mbp132-support/hardware
install -Dm0755 99-zz-mbp132-support.install %{buildroot}%{_prefix}/lib/kernel/install.d/99-zz-mbp132-support.install

install -Dm0755 updates %{buildroot}%{_libexecdir}/mbp132-support/updates
install -Dm0644 updates-lib %{buildroot}%{_libexecdir}/mbp132-support/updates-lib
for f in mbp132-updates.service mbp132-updates.timer; do
    install -Dm0644 "$f" "%{buildroot}%{_unitdir}/$f"
done

%check
bash -n updates
bash -n updates-lib
python3 tests/test_updates.py
bash -n hardware
bash -n mbp132-support
bash -n 99-zz-mbp132-support.install
bash mbp132-support --version | grep -Fx 'MacBook T1 Support Fedora 0.9.0-rc.1'

%pre
if [ "$1" -gt 1 ]; then
    prev=$(rpm -q --qf '%%{VERSION}-%%{RELEASE}\n' mbp132-support) || exit 1
    case "$prev" in
        0.8.0-0.1.beta.fc45|0.9.0-0.1.rc1.fc45) ;;
        *) echo "Unreviewed installed version $prev. Recover using that version before upgrading." >&2; exit 1 ;;
    esac
fi

%post
# Adopt Beta 1 state with no changes to its BLS entry, image or firmware.
if [ -d /var/lib/mbp132-fedora-alpha6 ]; then
    printf '%%s\n' mbp132-support > /etc/dnf/protected.d/mbp132-support-active.conf
fi

%preun
if [ "$1" -eq 0 ]; then
    for file in /var/lib/mbp132-fedora-alpha6 /boot/loader/entries/*-mbp132-alpha6.conf /boot/initramfs-*-mbp132-alpha6.img /usr/lib/firmware/mbp132-alpha6; do
        if [ -e "$file" ] || [ -L "$file" ]; then
            echo 'Boot stock Fedora and run mbp132-support remove before erasing the utility.' >&2
            exit 1
        fi
    done
fi

%files
%dir /etc/dnf/protected.d
%ghost %config(missingok,noreplace) /etc/dnf/protected.d/mbp132-support-active.conf
%license LICENSE
%doc README.md RECOVERY.md CHANGELOG.md NOTICE.md ACCEPTANCE.md
%{_unitdir}/mbp132-updates.service
%{_unitdir}/mbp132-updates.timer
%{_bindir}/mbp132-support
%{_libexecdir}/mbp132-support/
%{_prefix}/lib/kernel/install.d/99-zz-mbp132-support.install

%changelog
* Sun Dec 06 2026 MacBook T1 Support contributors <maintainers@invalid.example> - 0.9.0-0.1.rc1
- Package the Fedora 45 kernel-specific trial, update checks and stock recovery.
