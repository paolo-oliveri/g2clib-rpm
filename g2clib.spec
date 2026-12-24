# AEC (CCSDS, GRIB2 template 5.42, packingType grid_ccsds: ECMWF dissemination
# standard) needs libaec >= 1.0.6: off by default on EL 8 (libaec 1.0.2),
# where it can be forced with --with aec if a newer libaec-devel is available
%if 0%{?rhel} == 8
%bcond_with aec
%else
%bcond_without aec
%endif

%global macrosdir %(d=%{_rpmconfigdir}/macros.d; [ -d $d ] || d=%{_sysconfdir}/rpm; echo $d)

Name:           g2clib
Version:        2.1.0
Release:        1%{?dist}
Summary:        GRIB2 encoder/decoder and search/indexing routines in C

License:        LicenseRef-Fedora-Public-Domain
URL:            https://github.com/NOAA-EMC/NCEPLIBS-g2c
Source0:        https://github.com/NOAA-EMC/NCEPLIBS-g2c/archive/refs/tags/v%{version}.tar.gz
# Patch from degrib - appears to fix projection issues
Patch0:         https://github.com/paolo-oliveri/g2clib-rpm/raw/refs/heads/master/g2clib-degrib.patch

BuildRequires:  make cmake
BuildRequires:  gcc
BuildRequires:  libpng-devel jasper-devel zlib-devel
%if %{with aec}
BuildRequires:  libaec-devel >= 1.0.6
%endif

# Ignore debuginfo
%global debug_package %{nil}

%global g2clib g2c

%description
This library contains "C" decoder/encoder
routines for GRIB edition 2.  The user API for the GRIB2 routines
is described in ASCII file "grib2c.doc".


%package        devel
Summary:        Development files for %{name}
Provides:       %{name}-static = %{version}-%{release}
Provides:       %{name}-static%{?_isa} = %{version}-%{release}
Requires:       jasper-devel%{?_isa}
Requires:       libpng-devel%{?_isa}
Requires:       zlib-devel%{?_isa}
%if %{with aec}
Requires:       libaec-devel%{?_isa}
%endif

%description    devel
This library contains "C" decoder/encoder
routines for GRIB edition 2.  The user API for the GRIB2 routines
is described in file "user_manual.md".

The %{name}-devel package contains libraries and header files for
developing applications that use %{name}.


%prep
%setup -q -n NCEPLIBS-g2c-%{version}
%patch -P 0 -p1 -b .degrib

%build

%cmake -DUSE_AEC=%{?with_aec:ON}%{!?with_aec:OFF}
cd redhat-linux-build
make

%install
mkdir -p $RPM_BUILD_ROOT%{_libdir} $RPM_BUILD_ROOT%{_includedir}
install -p -m0644 redhat-linux-build/src/libg2c.a $RPM_BUILD_ROOT%{_libdir}/lib%{g2clib}.a
install -p -m0755 redhat-linux-build/src/libg2c.so.0 $RPM_BUILD_ROOT%{_libdir}/lib%{g2clib}.so.0
ln -s lib%{g2clib}.so.0 $RPM_BUILD_ROOT%{_libdir}/lib%{g2clib}.so
install -p -m0644 redhat-linux-build/src/grib2.h $RPM_BUILD_ROOT%{_includedir}
mkdir -p $RPM_BUILD_ROOT%{macrosdir}
echo %%g2clib %g2clib > $RPM_BUILD_ROOT%{macrosdir}/macros.g2clib

%files devel
%if !("%{g2clib}" == "g2c")
%exclude %{_libdir}/libg2c.so.0
%endif
%doc docs/user_guide.md
%{_libdir}/lib%{g2clib}.a
%{_libdir}/lib%{g2clib}.so.0
%{_libdir}/lib%{g2clib}.so
%{_includedir}/grib2.h
%{macrosdir}/macros.g2clib

%changelog
* Thu Dec 24 2026 Davide Sacchetti - 2.1.0-1
- Enable AEC (CCSDS, GRIB2 template 5.42) support: -DUSE_AEC=ON
  (off by default on EL 8, libaec too old; --with/--without aec)

* Thu May 29 2025 Paolo Oliveri <paul@oliveri.info> - 2.1.0-0
- Updated to version 2.1.0 and built for fedora 42 and RHEL 10

* Tue May 7  2024 Paolo Oliveri <paul@oliveri.info> - 1.6.4-0
- Rebuilt for RHEL 9

* Tue May 7  2024 Paolo Oliveri <paul@oliveri.info> - 1.9.0-0
- Updated to version 1.9.0 and built for Fedora 40

* Tue Apr 23 2024 Paolo Oliveri <paul@oliveri.info> - 1.6.4-0
- Updated to version 1.6.4 and rebuilt for RHEL 8

* Tue Feb 6  2024 Paolo Oliveri <paul@oliveri.info> - 1.8.0-0
- Updated to version 1.8.0 and built for Fedora 39

* Wed Jul 19 2023 Fedora Release Engineering <releng@fedoraproject.org> - 1.6.3-10
- Rebuilt for https://fedoraproject.org/wiki/Fedora_39_Mass_Rebuild

* Thu Jan 19 2023 Fedora Release Engineering <releng@fedoraproject.org> - 1.6.3-9
- Rebuilt for https://fedoraproject.org/wiki/Fedora_38_Mass_Rebuild

* Wed Dec 28 2022 Jos de Kloe <josdekloe@gmail.com> 1.6.3-8
- SPDX migration: "Public Domain" -> "LicenseRef-Fedora-Public-Domain"

* Thu Jul 21 2022 Fedora Release Engineering <releng@fedoraproject.org> - 1.6.3-7
- Rebuilt for https://fedoraproject.org/wiki/Fedora_37_Mass_Rebuild

* Mon Feb 14 2022 Mamoru TASAKA <mtasaka@fedoraproject.org> - 1.6.3-6
- jasper3: use wrapper entry point for jpeg2000 decoder

* Sun Feb 13 2022 Orion Poplawski <orion@nwra.com> - 1.6.3-4
- Rebuild for jasper 3

* Thu Jan 20 2022 Fedora Release Engineering <releng@fedoraproject.org> - 1.6.3-3
- Rebuilt for https://fedoraproject.org/wiki/Fedora_36_Mass_Rebuild

* Wed Jul 21 2021 Fedora Release Engineering <releng@fedoraproject.org> - 1.6.3-2
- Rebuilt for https://fedoraproject.org/wiki/Fedora_35_Mass_Rebuild

* Tue Mar 09 2021 Orion Poplawski <orion@nwra.com> - 1.6.3-1
- Update to 1.6.3

* Tue Jan 26 2021 Fedora Release Engineering <releng@fedoraproject.org> - 1.6.2-2
- Rebuilt for https://fedoraproject.org/wiki/Fedora_34_Mass_Rebuild

* Fri Jan 08 2021 Jos de Kloe <josdekloe@gmail.com> 1.6.2-1
- Update to new upstream version

* Mon Jul 27 2020 Fedora Release Engineering <releng@fedoraproject.org> - 1.6.0-10
- Rebuilt for https://fedoraproject.org/wiki/Fedora_33_Mass_Rebuild

* Sat Jul 18 04:25:52 GMT 2020 Orion Poplawski <orion@nwra.com> - 1.6.0-9
- Use %%{?_isa} for devel requires and provides

* Tue Jan 28 2020 Fedora Release Engineering <releng@fedoraproject.org> - 1.6.0-8
- Rebuilt for https://fedoraproject.org/wiki/Fedora_32_Mass_Rebuild

* Thu Jul 25 2019 Fedora Release Engineering <releng@fedoraproject.org> - 1.6.0-7
- Rebuilt for https://fedoraproject.org/wiki/Fedora_31_Mass_Rebuild

* Thu Jan 31 2019 Fedora Release Engineering <releng@fedoraproject.org> - 1.6.0-6
- Rebuilt for https://fedoraproject.org/wiki/Fedora_30_Mass_Rebuild

* Fri Jul 13 2018 Fedora Release Engineering <releng@fedoraproject.org> - 1.6.0-5
- Rebuilt for https://fedoraproject.org/wiki/Fedora_29_Mass_Rebuild

* Sat Feb 24 2018 Jos de Kloe <josdekloe@gmail.com> 1.6.0-4
- Add explicit BuildRequires for gcc

* Wed Feb 07 2018 Fedora Release Engineering <releng@fedoraproject.org> - 1.6.0-3
- Rebuilt for https://fedoraproject.org/wiki/Fedora_28_Mass_Rebuild

* Sun Dec 17 2017 Orion Poplawski <orion@nwra.com> - 1.6.0-2
- Define %%g2clib for dependent packages to use

* Sun Aug 13 2017 Jos de Kloe <josdekloe@gmail.com> 1.6.0-1
- Update to new upstream version

* Wed Aug 02 2017 Fedora Release Engineering <releng@fedoraproject.org> - 1.4.0-16
- Rebuilt for https://fedoraproject.org/wiki/Fedora_27_Binutils_Mass_Rebuild

* Wed Jul 26 2017 Fedora Release Engineering <releng@fedoraproject.org> - 1.4.0-15
- Rebuilt for https://fedoraproject.org/wiki/Fedora_27_Mass_Rebuild

* Fri Feb 10 2017 Fedora Release Engineering <releng@fedoraproject.org> - 1.4.0-14
- Rebuilt for https://fedoraproject.org/wiki/Fedora_26_Mass_Rebuild

* Mon Dec 5 2016 Orion Poplawski <orion@cora.nwra.com> - 1.4.0-13
- Add patch to fix build with jasper 2

* Fri Aug 12 2016 Michal Toman <mtoman@fedoraproject.org> - 1.4.0-12
- Add support for MIPS

* Wed Feb 03 2016 Fedora Release Engineering <releng@fedoraproject.org> - 1.4.0-11
- Rebuilt for https://fedoraproject.org/wiki/Fedora_24_Mass_Rebuild

* Wed Jun 17 2015 Fedora Release Engineering <rel-eng@lists.fedoraproject.org> - 1.4.0-10
- Rebuilt for https://fedoraproject.org/wiki/Fedora_23_Mass_Rebuild

* Wed Mar 25 2015 Orion Poplawski <orion@cora.nwra.com> - 1.4.0-9
- Fix 64bit detection to be automatic (bug #1203582)
- Add patch from degrib that appears to fix some projection issues

* Sat Aug 16 2014 Fedora Release Engineering <rel-eng@lists.fedoraproject.org> - 1.4.0-8
- Rebuilt for https://fedoraproject.org/wiki/Fedora_21_22_Mass_Rebuild

* Mon Jul 28 2014 Peter Robinson <pbrobinson@fedoraproject.org> 1.4.0-7
- Build aarch64/ppc64le with -fpic

* Sat Jun 07 2014 Fedora Release Engineering <rel-eng@lists.fedoraproject.org> - 1.4.0-6
- Rebuilt for https://fedoraproject.org/wiki/Fedora_21_Mass_Rebuild

* Sat Aug 03 2013 Fedora Release Engineering <rel-eng@lists.fedoraproject.org> - 1.4.0-5
- Rebuilt for https://fedoraproject.org/wiki/Fedora_20_Mass_Rebuild

* Wed Feb 13 2013 Fedora Release Engineering <rel-eng@lists.fedoraproject.org> - 1.4.0-4
- Rebuilt for https://fedoraproject.org/wiki/Fedora_19_Mass_Rebuild

* Thu Jan 10 2013 Orion Poplawski <orion@cora.nwra.com> - 1.4.0-3
- Add patch to fix possible segfault after calling simunpack with 0 values to
  unpack

* Tue Dec 11 2012 Peter Robinson <pbrobinson@fedoraproject.org> 1.4.0-2
- Build with -fpic on 32 bit too. Use -fpic on supported platforms over -fPIC

* Tue Oct 16 2012 Orion Poplawski <orion@cora.nwra.com> - 1.4.0-1
- Update to 1.4.0
- Rebase templates patch

* Thu Jul 19 2012 Fedora Release Engineering <rel-eng@lists.fedoraproject.org> - 1.2.3-5
- Rebuilt for https://fedoraproject.org/wiki/Fedora_18_Mass_Rebuild

* Fri Mar 9 2012 Orion Poplawski <orion@cora.nwra.com> - 1.2.3-4
- Add patch to avoid multiple definitions of templates

* Fri Mar 9 2012 Orion Poplawski <orion@cora.nwra.com> - 1.2.3-3
- Install drstemplates.h, gridtemplates.h, and pdstemplates.h

* Fri Jan 13 2012 Fedora Release Engineering <rel-eng@lists.fedoraproject.org> - 1.2.3-2
- Rebuilt for https://fedoraproject.org/wiki/Fedora_17_Mass_Rebuild

* Wed Nov 16 2011 Orion Poplawski <orion@cora.nwra.com> - 1.2.3-1
- Update to 1.2.3

* Mon Oct 10 2011 Orion Poplawski <orion@cora.nwra.com> - 1.2.2-2
- Add -fPIC to 64-bit builds

* Wed Mar 16 2011 Orion Poplawski <orion@cora.nwra.com> - 1.2.2-1
- Update to 1.2.2

* Thu Feb 17 2011 Orion Poplawski <orion@cora.nwra.com> - 1.2.1-3
- Define __64BIT__ when compiling on 64 bit machines (bug #678202)
- Add patch to deal with different format specifiers on 64 bit machines

* Tue Feb 08 2011 Fedora Release Engineering <rel-eng@lists.fedoraproject.org> - 1.2.1-2
- Rebuilt for https://fedoraproject.org/wiki/Fedora_15_Mass_Rebuild

* Sat Oct 2 2010 Orion Poplawski <orion@cora.nwra.com> - 1.2.1-1
- Update to 1.2.1

* Fri Apr 16 2010 Orion Poplawski <orion@cora.nwra.com> - 1.2.0-1
- Update to 1.2.0

* Fri Jul 24 2009 Fedora Release Engineering <rel-eng@lists.fedoraproject.org> - 1.1.9-2
- Rebuilt for https://fedoraproject.org/wiki/Fedora_12_Mass_Rebuild

* Thu Jul 16 2009 Orion Poplawski <orion@cora.nwra.com> - 1.1.9-1
- Update to 1.1.9

* Fri Apr 17 2009 Orion Poplawski <orion@cora.nwra.com> - 1.1.8-1
- Update to 1.1.8

* Tue Feb 24 2009 Fedora Release Engineering <rel-eng@lists.fedoraproject.org> - 1.1.7-2
- Rebuilt for https://fedoraproject.org/wiki/Fedora_11_Mass_Rebuild

* Thu Aug 28 2008 Orion Poplawski <orion@cora.nwra.com> - 1.1.7-1
- Update to 1.1.7
- Add quotes around %%{__cc} as it can be multi-word

* Tue Feb 19 2008 Fedora Release Engineering <rel-eng@fedoraproject.org> - 1.0.5-4
- Autorebuild for GCC 4.3

* Tue Jan 22 2008 Orion Poplawski <orion@cora.nwra.com> 1.0.5-3
- Remove %%{?_smp_mflags}, makefile is not parallel make safe

* Fri Dec 14 2007 Patrice Dumas <pertusus@free.fr> 1.0.5-2
- Add the mail message precising the license

* Thu Dec 13 2007 Orion Poplawski <orion@cora.nwra.com> 1.0.5-1
- Update to 1.0.5

* Fri Aug 24 2007 Patrice Dumas <pertusus@free.fr> 1.0.4-1
- initial packaging
