%global debug_package %{nil}
%global user prometheus
%global group prometheus

Name:    redis_exporter
Version: 1.99.0
Release: 1%{?dist}
Summary: Prometheus exporter for Redis server metrics
License: MIT
URL:     https://github.com/oliver006/redis_exporter

Source0: https://github.com/oliver006/redis_exporter/releases/download/v%{version}/%{name}-v%{version}.linux-amd64.tar.gz
Source1: %{name}.unit
Source2: %{name}.default

%{?systemd_requires}
Requires(pre): shadow-utils

%description
Prometheus exporter for Redis metrics. Supports Redis 2.x, 3.x, 4.x, 5.x and 6.x

%prep
%setup -q -n %{name}-v%{version}.linux-amd64

%build
/bin/true

%install
mkdir -vp %{buildroot}%{_sharedstatedir}/prometheus
install -D -m 755 %{name} %{buildroot}%{_bindir}/%{name}
install -D -m 644 %{SOURCE2} %{buildroot}%{_sysconfdir}/default/%{name}
install -D -m 644 %{SOURCE1} %{buildroot}%{_unitdir}/%{name}.service

%pre
getent group prometheus >/dev/null || groupadd -r prometheus
getent passwd prometheus >/dev/null || \
useradd -r -g prometheus -d %{_sharedstatedir}/prometheus -s /sbin/nologin -c "Prometheus services" prometheus
exit 0

%post
%systemd_post %{name}.service

%preun
%systemd_preun %{name}.service

%postun
%systemd_postun %{name}.service

%files
%defattr(-,root,root,-)
%{_bindir}/%{name}
%config(noreplace) %{_sysconfdir}/default/%{name}
%dir %attr(755, %{user}, %{group}) %{_sharedstatedir}/prometheus
%{_unitdir}/%{name}.service

%changelog
* Sat Nov 28 2026 Ivan Garcia <igarcia@cloudox.org> - 1.99.0-1
- Update to 1.99.0
- Publish RPMs as GitHub release assets instead of copying them over SSH
- 1.99.0: fix: don't put the Redis address in the scrape error when it can't be parsed #1223
- 1.98.0: fix: count usec for commands with _ or - in the latency histogram sum #1214
- 1.98.0: fix: don't report unknown stream group lag and entries-read as 0 #1215
- 1.98.0: fix: keep check-keys pipeline replies aligned when TYPE fails #1216
- 1.98.0: Accept /scrape query parameters with underscores #1217
- 1.98.0: Bump golang.org/x/crypto from 0.58.0 to 0.59.0 #1220
- 1.97.0: Add opt-in KEYSIZES metrics (Redis 8.0+) #1209
- 1.97.0: Add options to exclude slowlog and commandlog metrics #1210
- 1.97.0: fix: return an error when the CA cert file has no PEM certificates #1213
- 1.96.0: Add opt-in aggregate idle client metric #1203
- 1.96.0: Add Redis 8 IO threads section metrics #1206
- 1.95.0: Add CLUSTER SLOT-STATS metrics #1187
- 1.95.0: Support Valkey cluster databases #1202
- 1.94.0: Don't rely on INFO commandstats field order #1197
- 1.94.0: Bump golang.org/x/crypto to 0.58.0 and client_golang to 1.25.0 #1200 #1201
- 1.93.0: [Security] Correctly set minimumVersion when creating TLS server config
- 1.92.1: Set Golang version in go.mod to 1.26 (no functional changes) #1192
- 1.92.0: Bump golang.org/x/crypto to 0.57.0 #1185
- 1.92.0: Bump golang to 1.27 for tests, release binaries and docker images #1188
- 1.92.0: check-streams: only SCAN for keys of type stream #1189
- 1.92.0: Suppress error logs for unknown LATENCY commands #1190
* Tue Sep 22 2026 Ivan Garcia <igarcia@cloudox.org> - 1.91.1-1
- Bump version to 1.91.1
* Sat Sep 05 2026 Ivan Garcia <igarcia@cloudox.org> - 1.90.0-1
- Bump to 1.90.0
* Thu Aug 06 2026 Ivan Garcia <igarcia@cloudox.org> - 1.88.0-1
- Add stream_entries_added_total
* Wed Jun 10 2026 Ivan Garcia <igarcia@cloudox.org> - 1.86.0-1
- Initial packaging for the 1.86.0 branch
