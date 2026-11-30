#!/usr/bin/env bash
# Constrói a ISO do Gamer OS. Corre num Debian 12 / Ubuntu 22.04+ (máquina real, VM ou contentor).
# NÃO mexe em discos do computador: trabalha apenas dentro da pasta live/.
#   ./build.sh deps    -> instala as ferramentas necessárias (precisa de root)
#   ./build.sh         -> constrói a ISO (precisa de root) e deixa-a em output/
set -euo pipefail
cd "$(dirname "$0")"

if [[ "${1:-}" == "deps" ]]; then
    apt-get update
    apt-get install -y live-build debootstrap squashfs-tools xorriso mtools dosfstools \
        grub-efi-amd64-bin grub-pc-bin syslinux syslinux-utils isolinux ca-certificates
    echo "Ferramentas instaladas."; exit 0
fi

[[ $EUID -eq 0 ]] || { echo "Executa como root:  sudo ./build.sh" >&2; exit 1; }
command -v lb >/dev/null || { echo "live-build não instalado. Corre primeiro:  sudo ./build.sh deps" >&2; exit 1; }

echo ">> A limpar construções anteriores..."
( cd live && lb clean --purge >/dev/null 2>&1 || true )
echo ">> A configurar..."
( cd live && lb config )
echo ">> A construir (demora 30-90 min e descarrega ~2-3 GB)..."
( cd live && lb build ) 2>&1 | tee live/build.log

mkdir -p output
ISO=$(ls live/*.iso 2>/dev/null | head -1 || true)
[[ -n "$ISO" ]] || { echo "ERRO: não foi gerada nenhuma ISO. Vê live/build.log" >&2; exit 1; }
mv "$ISO" output/gameros-0.1-amd64.iso
OUT=output/gameros-0.1-amd64.iso

# --- Verificações de compatibilidade ---
LIMITE=$((3600*1024*1024))   # ~3,5 GiB: cabe numa pen de 4 GB e respeita o limite de 4 GiB por ficheiro do FAT32
TAM=$(stat -c %s "$OUT")
echo ">> Tamanho da ISO: $((TAM/1024/1024)) MiB (limite para pen de 4 GB: $((LIMITE/1024/1024)) MiB)"
if (( TAM > LIMITE )); then
    echo "ERRO: a ISO é demasiado grande para uma pen de 4 GB. Remove pacotes de live/config/package-lists/." >&2; exit 1
fi
if xorriso -indev "$OUT" -find /live -name 'vmlinuz*' 2>/dev/null | grep -q 'amd64'; then
    echo ">> Kernel de 64 bits (amd64): OK"
else
    echo "ERRO: não encontrei kernel amd64 na ISO." >&2; exit 1
fi
if xorriso -indev "$OUT" -find /EFI -name '*.efi' 2>/dev/null | grep -qi 'efi'; then
    echo ">> Arranque UEFI: ficheiros EFI presentes"
else
    echo "AVISO: não encontrei ficheiros EFI na ISO." >&2
fi
( cd output && sha256sum gameros-0.1-amd64.iso | tee gameros-0.1-amd64.iso.sha256 )
echo ">> Pronto: $OUT  (AINDA NÃO TESTADA até a abrires numa VM e na pen)"
