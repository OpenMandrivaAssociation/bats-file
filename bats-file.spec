# disable tests on ABF, they pass in local builds
%bcond tests 0

Name:		bats-file
Version:	0.4.0
Release:	1
Summary:	Common filesystem assertions for Bats
URL:		https://github.com/bats-core/bats-file
License:	CC0-1.0
Group:		Development/Tools
Source0:	https://github.com/bats-core/bats-file/archive/v%{version}/%{name}-%{version}.tar.gz
# Add install.sh
Patch0:		https://github.com/bats-core/bats-file/commit/84d16930dcf2f2c66ce3e7122d5fb494b2e05f52.patch#/add-install.sh.patch

BuildArch:	noarch
BuildRequires:	bash
BuildRequires:	bats
BuildRequires:	coreutils
BuildRequires:	bats-support
Requires:	bash
Requires:	bats
Requires:	bats-support

%description
%{name} is a helper library providing common filesystem related
assertions and helpers for Bats.

Assertions are functions that perform a test and output relevant
information on failure to help debugging.

They return 1 on failure and 0 otherwise.

Output, formatted for readability, is sent to the standard error
to make assertions usable outside of @test blocks too.

Features:

    assertions
    temporary directory handling

%prep
%autosetup -p1
# disable tests that require root
sed 's/command -v sudo/command -v doesnotexist/g' -i test/test_helper.bash
rm test/54-assert-10-assert_character_exists.bats \
	test/54-assert-11-assert_character_not_exists.bats \
	test/55-assert-10-assert_block_exists.bats \
	test/55-assert-11-assert_block_not_exists.bats \
	test/57-assert-10-assert_socket_exists.bats \
	test/59-assert-10-assert_file_owner.bats \
	test/59-assert-11-assert_not_file_owner.bats \
	test/70-temp-11-temp_del.bats


%install
./install.sh %{buildroot}%{_prefix}


%if %{with tests}
%check
BATS_LIB_PATH=%{_prefix}/lib/bats/ bats --tap test
%endif

%files
%doc README.md
%license LICENSE
%{_prefix}/lib/bats/%{name}

