# Como construir a ISO

## A) GitHub Actions (recomendado a partir do Windows 11, gratuito)
1. Cria um repositório novo em github.com (pode ser privado).
2. Carrega esta pasta toda (inclui a pasta oculta `.github`).
3. Separador **Actions** → «Construir ISO do Gamer OS» → **Run workflow**.
4. Espera ~1 hora. Em *Artifacts* descarrega `gameros-iso` (ISO + checksum SHA256).
O `build.sh` falha de propósito se a ISO passar de ~3,5 GiB (não caberia numa pen de 4 GB) ou se não for de 64 bits.

## B) Máquina virtual Debian 12 (VirtualBox)
VM com ≥ 4 GB RAM, ≥ 40 GB disco e internet. Dentro dela: `sudo ./build.sh deps` e `sudo ./build.sh`. A ISO fica em `output/`.

## C) Linux real (Debian 12 / Ubuntu 22.04+): igual ao B.

## Testar ANTES de gravar na pen
VirtualBox → nova VM com **EFI ativado** (Sistema → Ativar EFI) → liga a ISO → arranca. Só depois grava na pen.

## Alterar o design
`python3 tools/gerar_assets.py`
