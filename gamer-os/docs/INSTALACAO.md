# Instalar o Gamer OS (sem perder o Windows 11)

> Regra de ouro: **Live USB primeiro**. Só instalas quando estiveres satisfeito.

## Requisitos
Pen USB de **4 GB ou mais** (a tua de 8 GB serve) · PC de **64 bits** (Intel Core i5 ou outro x86_64) · UEFI (BIOS legado também funciona) · 4 GB de RAM ou mais recomendados.

## Fase 1 — Experimentar sem instalar (Live USB)
O Windows 11 **não é alterado**.

1. Descarrega o **Rufus** (rufus.ie) e liga a pen (será apagada! confirma que não tem nada importante).
2. No Rufus: Dispositivo = a tua pen; Seleção de arranque = `gameros-0.1-amd64.iso`; Esquema de partição = **GPT**; Sistema alvo = **UEFI (sem CSM)**.
3. Clica em Iniciar. Se perguntar, escolhe **«Escrever em modo Imagem ISO»** (usa o modo DD só se a pen não arrancar).
4. Reinicia e abre o menu de arranque (normalmente **F12**, **F9**, **Esc** ou **F10**, conforme a marca) e escolhe «UEFI: nome da pen».
5. Utilizador: `gamer` · Palavra-passe: `live`.

## Fase 2 — Arranque duplo (Windows 11 + Gamer OS)
Só depois da Fase 1 e com cópia de segurança dos teus ficheiros.

**No Windows 11:**
1. Guarda a **chave de recuperação do BitLocker**: https://account.microsoft.com/devices/recoverykey
2. **Desativa o Arranque Rápido**: Painel de Controlo → Opções de Energia → *Escolher o que fazem os botões de energia* → desmarcar «Ativar arranque rápido».
3. **Reduz a partição**: tecla Windows → «Gestão de discos» → botão direito em **C:** → *Reduzir volume* → **≥ 60 000 MB**. Fica «Espaço não atribuído». **Não formates.**

**No instalador (ícone «Instalar Gamer OS»):**
4. Escolhe **«Instalar ao lado»** ou **«Partições manuais»**. A opção «Apagar disco» foi removida de propósito.
5. Em manual: no espaço livre cria uma partição `ext4` com ponto de montagem `/`. **Reutiliza** a partição EFI existente (FAT32) em `/boot/efi` **sem a formatar**. Não toques nas partições NTFS/Microsoft.
6. Confirma o resumo antes de avançar.

**Depois:** ao ligar aparece o menu GRUB com **Gamer OS** e **Windows Boot Manager** (10 s para escolher).

## Resolução de problemas
- **Não arranca da pen:** tenta desativar temporariamente o Secure Boot na UEFI.
- **Windows não aparece no menu:** no Gamer OS corre `sudo update-grub`.
- **Voltar a arrancar direto no Windows:** na UEFI põe «Windows Boot Manager» em primeiro. Nada foi apagado.
- **BitLocker pede chave:** usa a chave guardada no passo 1.
- **Placa NVIDIA:** depois de instalar, corre `gameros-drivers`.
