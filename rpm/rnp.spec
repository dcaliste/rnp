Name:       rnp
Summary:    OpenPGP (RFC4880) tools
Version:    0.18.1
Release:    2
License:    BSD-2-Clause AND Apache-2.0 AND MIT
URL:        https://github.com/rnpgp/rnp
Source0:    %{name}-%{version}.tar.bz2

Requires(post): /sbin/ldconfig
Requires(postun): /sbin/ldconfig
BuildRequires:  cmake
BuildRequires:  git
BuildRequires:  pkgconfig
BuildRequires:  pkgconfig(zlib)
BuildRequires:  bzip2-devel
BuildRequires:  openssl-devel
BuildRequires:  json-c-devel
BuildRequires:  gnupg2

%description
RNP is a set of OpenPGP (RFC4880) tools.

%package -n librnp
Summary:    Library for all OpenPGP functions

%description -n librnp
librnp is the library used by RNP for all OpenPGP functions,
useful for developers to build against, different from GPGME.

%package -n librnp-devel
Summary:    Header files and development libraries for librnp
Requires:   librnp = %{version}-%{release}

%description -n librnp-devel
This package contains the files necessary to develop
applications using librnp.

%prep
%autosetup -p1 -n %{name}-%{version}/upstream

%build
if [ ! -d build ] ; then mkdir build ; fi ; cd build
cmake -DCMAKE_INSTALL_PREFIX=/usr \
      -DBUILD_SHARED_LIBS:BOOL=TRUE \
      -DINSTALL_STATIC_LIBS:BOOL=OFF \
      -DCRYPTO_BACKEND:STRING=openssl \
      -DSYSTEM_LIBSEXPP:BOOL=OFF \
      -DENABLE_COVERAGE:BOOL=OFF \
      -DENABLE_SANITIZERS:BOOL=OFF \
      -DENABLE_SANITIZERS:BOOL=OFF \
      -DENABLE_FUZZERS:BOOL=OFF \
      -DENABLE_DOC:BOOL=OFF \
      -DBUILD_TESTING:BOOL=OFF \
      -DDOWNLOAD_RUBYRNP:BOOL=OFF \
          ..
%make_build

%install
cd build
make install DESTDIR=%{buildroot}

%post -n librnp -p /sbin/ldconfig

%postun -n librnp -p /sbin/ldconfig

%files
%{_bindir}/rnp
%{_bindir}/rnpkeys

%files -n librnp
%{_libdir}/librnp.so.*

%files -n librnp-devel
%{_includedir}/rnp
%{_libdir}/librnp.so
%{_libdir}/pkgconfig/librnp.pc
%{_libdir}/cmake/rnp
