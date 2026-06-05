# Havoc C2 Installation Notes (Kali Linux)

Havoc C2를 Kali Linux 환경에서 설치하고 빌드하면서 확인한 내용들을 정리한 문서입니다.

버전이나 환경에 따라 일부 의존성 이슈가 발생할 수 있으므로, 실제 구축 과정에서 확인한 내용 위주로 기록합니다.

---

## Prerequisites

빌드에 필요한 패키지를 설치합니다.

```bash
sudo apt update

sudo apt install -y \
git build-essential apt-utils cmake \
libfontconfig1 libglu1-mesa-dev libgtest-dev \
libspdlog-dev libboost-all-dev libncurses5-dev \
libgdbm-dev libssl-dev libreadline-dev \
libffi-dev libsqlite3-dev libbz2-dev \
mesa-common-dev qtbase5-dev qtchooser \
qt5-qmake qtbase5-dev-tools \
libqt5websockets5 libqt5websockets5-dev \
qtdeclarative5-dev golang-go python3-dev \
mingw-w64 nasm
```

테스트 환경 기준:

* Kali Linux 2026.1
* Python 3.10+
* Go 1.18+

---

## Clone Repository

```bash
git clone https://github.com/HavocFramework/Havoc.git

cd Havoc
```

---

## Teamserver Build

### Go Dependencies

```bash
cd teamserver

go mod download golang.org/x/sys
go mod download github.com/ugorji/go

cd ..
```

`github.com/ugorji/go` 다운로드 과정에서 에러가 발생하는 경우가 있었지만, 실제 빌드는 정상적으로 진행되었습니다.

환경에 따라 다를 수 있으므로 직접 확인이 필요합니다.

### Build

```bash
make ts-build
```

권한 관련 에러가 발생하는 경우 관리자 권한으로 다시 시도합니다.

### Run

```bash
./havoc server --profile ./profiles/havoc.yaotl -v --debug
```

실행 전에는 `profiles/havoc.yaotl` 파일의 기본 설정을 확인하는 것을 권장합니다.

---

## Client Build

### Build

```bash
make client-build
```

권한 관련 에러가 발생하는 경우 관리자 권한으로 다시 시도합니다.

### Run

```bash
./havoc client
```

---

## Notes

현재 저장소는 다음 내용을 중심으로 정리할 예정입니다.

* Havoc 기본 사용법
* Teamserver 운영
* Listener 구성
* Demon 생성 및 실행
* Build / Runtime Troubleshooting
* Custom Loader 연동 테스트
* Process Injection 실험
* OPSEC 관련 학습 내용

실제 운영보다는 C2 구조와 동작 방식을 이해하기 위한 개인 연구 목적으로 기록합니다.
