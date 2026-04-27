#!/usr/bin/env bash
#
# strip-rar-support.sh — удалить файлы, связанные с RAR, из исходного архива 7-Zip
#
# Использование:
#   strip-rar-support.sh /путь/к/7zip-<версия>.tar.gz
#
# Результат:
#   Рядом с исходником появится архив <корень_архива>.tar.zst без кода RAR.
#
# Требования:
#   - tar с поддержкой --zstd (GNU tar 1.31+)
#   - zstd (обычно тянется автоматически вместе с tar)
#

set -Eeuo pipefail

# --- функции ---

usage() {
  echo "Использование: $0 /путь/к/7zip-<версия>.tar.gz" >&2
  exit 1
}

die() {
  echo "Ошибка: $*" >&2
  exit 1
}

# Уборка временного каталога в любом случае (в т.ч. при ошибках)
TEMP_DIR=""
cleanup() {
  if [[ -n "${TEMP_DIR}" && -d "${TEMP_DIR}" ]]; then
    rm -rf -- "${TEMP_DIR}"
  fi
}
trap cleanup EXIT

# --- проверки входных данных ---

[[ $# -eq 1 ]] || usage

ORIG_TARBALL=$1
[[ -f "${ORIG_TARBALL}" ]] || die "файл не найден: ${ORIG_TARBALL}"

# Проверяем поддержку --zstd
if ! tar --help 2>/dev/null | grep -q -- "--zstd"; then
  die "ваш tar не поддерживает --zstd. Установите GNU tar с поддержкой zstd."
fi

# --- подготовка ---

# Создаём временный каталог
TEMP_DIR="$(mktemp -d)"
# Абсолютный путь к исходному архиву и каталогу вывода
ORIG_TARBALL_ABS="$(readlink -f -- "${ORIG_TARBALL}")"
OUT_DIR="$(dirname -- "${ORIG_TARBALL_ABS}")"

echo "[*] Распаковка: ${ORIG_TARBALL_ABS}"

# Распаковываем в TEMP_DIR
tar -C "${TEMP_DIR}" -xf "${ORIG_TARBALL_ABS}"

# Определяем корневой каталог архива (ожидается один верхнеуровневый каталог)
mapfile -t top_entries < <(tar -tf "${ORIG_TARBALL_ABS}" | awk -F/ 'NF==1{print $0} NF>1{print $1"/"}' | sort -u)
# Фильтруем до директорий верхнего уровня
mapfile -t roots < <(printf '%s\n' "${top_entries[@]}" | grep '/$' || true)

if [[ "${#roots[@]}" -ne 1 ]]; then
  echo "Найдено верхнеуровневых директорий: ${#roots[@]}"
  printf 'Содержимое верха архива:\n'; printf '  %s\n' "${top_entries[@]}"
  die "ожидался ровно один корневой каталог в архиве"
fi

SRC_DIR="${roots[0]%/}"  # убираем завершающий '/'
SRC_PATH="${TEMP_DIR}/${SRC_DIR}"

[[ -d "${SRC_PATH}" ]] || die "корневой каталог архива не найден после распаковки: ${SRC_PATH}"

echo "[*] Корневой каталог архива: ${SRC_DIR}"

# --- удаление RAR-частей ---

echo "[*] Удаление исходников RAR из ${SRC_DIR}"

# Список целевых путей (только внутри SRC_PATH)
targets=(
  "CPP/7zip/Archive/Rar"
  "CPP/7zip/Compress"
  "CPP/7zip/Crypto"
  "DOC/unRarLicense.txt"
)

# Удаляем точечно:
#  - полностью каталог Archive/Rar
#  - отдельные файлы Compress/Rar*.* и Crypto/Rar*.*
#  - лицензию unRar
(
  cd -- "${SRC_PATH}"

  # 1) Полный каталог Archive/Rar
  if [[ -d "CPP/7zip/Archive/Rar" ]]; then
    rm -rf -- "CPP/7zip/Archive/Rar"
    echo "  - удалён каталог CPP/7zip/Archive/Rar"
  fi

  # 2) Файлы Compress/Rar*.* (не трогаем остальное)
  shopt -s nullglob
  rar_compress=(CPP/7zip/Compress/Rar*.*)
  if (( ${#rar_compress[@]} )); then
    rm -f -- "${rar_compress[@]}"
    echo "  - удалены файлы CPP/7zip/Compress/Rar*.*"
  fi

  # 3) Файлы Crypto/Rar*.*
  rar_crypto=(CPP/7zip/Crypto/Rar*.*)
  if (( ${#rar_crypto[@]} )); then
    rm -f -- "${rar_crypto[@]}"
    echo "  - удалены файлы CPP/7zip/Crypto/Rar*.*"
  fi

  # 4) Текст лицензии unRAR
  if [[ -f "DOC/unRarLicense.txt" ]]; then
    rm -f -- "DOC/unRarLicense.txt"
    echo "  - удалён DOC/unRarLicense.txt"
  fi
)

# --- упаковка результата ---

OUT_TARBALL="${OUT_DIR}/${SRC_DIR}.tar.zst"
echo "[*] Упаковка очищенного исходника в: ${OUT_TARBALL}"

# - --zstd: сжатие zstd
# - -c: запись в stdout (здесь не используется, т.к. -f с именем файла)
# - -f: имя выходного файла
tar --zstd -cf "${OUT_TARBALL}" -C "${TEMP_DIR}" "${SRC_DIR}"

# Проверяем, что файл появился и не пустой
if [[ ! -s "${OUT_TARBALL}" ]]; then
  die "не удалось создать архив: ${OUT_TARBALL}"
fi

echo "[✓] Готово: ${OUT_TARBALL}"
