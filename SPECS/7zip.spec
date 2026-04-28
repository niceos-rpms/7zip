%global make_opts DEBUG_BUILD=1 DISABLE_RAR=1 LOCAL_FLAGS="%{optflags}" -f makefile.gcc
# RU: Последний сборочный релиз сейчас — 16.02-32.
# EN: The last packaging release currently is 16.02-32.
%global obs_ver 16.03

Name:           7zip
Version:        25.01
Release:        1%{?dist}
Summary:        File archiver
Summary(ru):    Архиватор файлов

License:        LGPL-2.1-or-later AND BSD-3-Clause AND BSD-2-Clause AND LicenseRef-Fedora-Public-Domain
URL:            https://7-zip.org

# RU: Из DOC/License.txt:
# EN: From DOC/License.txt:
# RU: - CPP/7zip/Compress/Rar*: лицензия «GNU LGPL» с «ограничением лицензии unRAR».
# EN: - CPP/7zip/Compress/Rar*: "GNU LGPL" with "unRAR license restriction".
# RU:   => поставляем исходный архив с удалённой поддержкой RAR.
# EN:   => we ship sources with RAR support removed.
# RU: - CPP/7zip/Compress/LzfseDecoder.cpp: «BSD 3-clause».
# EN: - CPP/7zip/Compress/LzfseDecoder.cpp: "BSD 3-clause".
# RU: - C/ZstdDec.c: «BSD 3-clause».
# EN: - C/ZstdDec.c: "BSD 3-clause".
# RU: - C/Xxh64.c: «BSD 2-clause».
# EN: - C/Xxh64.c: "BSD 2-clause".
# RU: - Некоторые файлы находятся в общественном достоянии (public domain), если это явно указано в исходнике.
# EN: - Some files are in the public domain if explicitly stated in sources.
# RU: - «GNU LGPL» для всех остальных файлов; если в файле нет информации о лицензии — считать его LGPL-2.1-or-later.
# EN: - "GNU LGPL" for all other files; if a file lacks license info, treat it as LGPL-2.1-or-later.

# RU: Очищаем исходники от поддержки RAR с помощью strip-rar-support.sh.
# EN: Strip RAR support from sources using strip-rar-support.sh.
#Source:         https://github.com/ip7z/7zip/archive/refs/tags/25.01.tar.gz
Source0:       %{name}-%{version}.tar.zst
Source02:       strip-rar-support.sh

# RU: Патч добавляет поиск 7z.so в каталоге libexec, чтобы не городить костыли
# RU: с размещением бинаря 7z рядом и вызовом через обёртку.
# EN: Patch makes 7z search for 7z.so in libexec to avoid wrapper hacks.
Patch:          https://src.fedoraproject.org/rpms/7zip/raw/rawhide/f/7zip-find-so-in-libexec.diff

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://git.niceos.ru/CORE/specs/src/branch/main/%{name}

BuildRequires:  gcc-c++
BuildRequires:  make

# RU: Пакет p7zip-plugins предоставляет бинарник 7z.
# EN: The p7zip-plugins package provides the 7z binary.
Provides:       p7zip-plugins = %{version}-%{release}
Obsoletes:      p7zip-plugins < %{obs_ver}

%global _description_en %{expand:
7-Zip is a file archiver with a high compression ratio. Key features:

* High compression in the 7z format using LZMA and LZMA2 algorithms
* Supported formats:
  * Pack/unpack: 7z, XZ, BZIP2, GZIP, TAR, ZIP, and WIM
  * Unpack only: AR, ARJ, CAB, CHM, CPIO, CramFS, DMG, EXT, FAT,
    GPT, HFS, IHEX, ISO, LZH, LZMA, MBR, MSI, NSIS, NTFS, QCOW2,
    RPM, SquashFS, UDF, UEFI, VDI, VHD, VMDK, WIM, XAR, and Z
* For ZIP and GZIP, 7-Zip provides a 2–10% better compression ratio
  than PKZip and WinZip
* Strong AES-256 encryption in 7z and ZIP formats
* Powerful command-line version}

%global _description_ru %{expand:
7-Zip — это архиватор файлов с высоким коэффициентом сжатия. Основные возможности
7-Zip:

* Высокий уровень сжатия в формате 7z с алгоритмами LZMA и LZMA2
* Поддерживаемые форматы:
  * Упаковка/распаковка: 7z, XZ, BZIP2, GZIP, TAR, ZIP и WIM
  * Только распаковка: AR, ARJ, CAB, CHM, CPIO, CramFS, DMG, EXT, FAT,
    GPT, HFS, IHEX, ISO, LZH, LZMA, MBR, MSI, NSIS, NTFS, QCOW2,
    RPM, SquashFS, UDF, UEFI, VDI, VHD, VMDK, WIM, XAR и Z.
* Для форматов ZIP и GZIP 7-Zip обеспечивает коэффициент сжатия на
  2–10 % лучше, чем PKZip и WinZip
* Сильное шифрование AES-256 в форматах 7z и ZIP
* Мощная консольная версия}

%description
%{_description_en}

%description -l ru
%{_description_ru}

%package        reduced
Summary:        Standalone 7-Zip console (7z-only, reduced)
Summary(ru):    Самостоятельная консольная версия 7-Zip с поддержкой только 7z (урезанная версия)

%description -n %{name}-reduced
%{_description_en}

%description -l ru -n %{name}-reduced
%{_description_ru}

%package        standalone
Summary:        Standalone 7-Zip console for selected formats
Summary(ru):    Самостоятельная консольная версия 7-Zip с поддержкой только отдельных форматов

# RU: Пакет p7zip предоставляет 7za.
# EN: The p7zip package provides 7za.
Provides:       p7zip = %{version}-%{release}
Obsoletes:      p7zip < %{obs_ver}

%description -n %{name}-standalone
%{_description_en}

This variant supports only 7z/xz/cab/zip/gzip/bzip2/tar.

%description -l ru -n %{name}-standalone
%{_description_ru}

Данная версия поддерживает только 7z/xz/cab/zip/gzip/bzip2/tar.

%package        standalone-all
Summary:        Standalone 7-Zip console with all formats
Summary(ru):    Самостоятельная консольная версия 7-Zip с поддержкой всех форматов

%description -n %{name}-standalone-all
%{_description_en}

%description -l ru -n %{name}-standalone-all
%{_description_ru}

%prep
%autosetup -p1

%build
# 7z.so
%make_build %make_opts -C CPP/7zip/Bundles/Format7zF/

# 7z
%make_build %make_opts LOCAL_FLAGS="%{optflags} -DZ7_EXTERNAL_CODECS" -C CPP/7zip/UI/Console/

# 7za
%make_build %make_opts -C CPP/7zip/Bundles/Alone/

# 7zr
%make_build %make_opts -C CPP/7zip/Bundles/Alone7z/

# 7zz
%make_build %make_opts -C CPP/7zip/Bundles/Alone2/

%install
install -Dpm 755 ./CPP/7zip/UI/Console/_o/7z %{buildroot}%{_bindir}/7z

# RU: 7z.so устанавливается в libexec и загружается самим 7z; ldconfig не требуется.
# EN: 7z.so is installed into libexec and loaded by 7z itself; ldconfig is not needed.
install -Dpm 755 ./CPP/7zip/Bundles/Format7zF/_o/7z.so %{buildroot}%{_libexecdir}/%{name}/7z.so

install -Dpm 755 ./CPP/7zip/Bundles/Alone/_o/7za %{buildroot}%{_bindir}/7za
install -Dpm 755 ./CPP/7zip/Bundles/Alone7z/_o/7zr %{buildroot}%{_bindir}/7zr
install -Dpm 755 ./CPP/7zip/Bundles/Alone2/_o/7zz %{buildroot}%{_bindir}/7zz

%files
%license DOC/License.txt DOC/copying.txt
%doc DOC/readme.txt DOC/7zC.txt DOC/7zFormat.txt DOC/lzma.txt
%{_bindir}/7z
%{_libexecdir}/%{name}/

%files reduced
%license DOC/License.txt DOC/copying.txt
%{_bindir}/7zr

%files standalone
%license DOC/License.txt DOC/copying.txt
%{_bindir}/7za

%files standalone-all
%license DOC/License.txt DOC/copying.txt
%{_bindir}/7zz

%changelog
* Sun Jan 11 2026 NiceOS Team <niceos@ncsgp.ru> - 25.01-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
