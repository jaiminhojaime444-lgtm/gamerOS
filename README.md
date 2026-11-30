# GAMER OS (v0.1, em desenvolvimento)

Sistema Linux (base **Debian 12**, **64 bits**, **XFCE**) para gamers, em português, preto e vermelho.
ISO híbrida (UEFI + BIOS), gravável com Rufus, com modo **Live USB** e instalador **Calamares**.

## Compatibilidade
- **Pen USB:** mínimo **4 GB** (o `build.sh` recusa ISOs acima de ~3,5 GiB). A de 8 GB serve.
- **Processador:** 64 bits (x86_64), incluindo qualquer **Intel Core i5**. Traz `intel-microcode` e drivers gráficos Mesa (Intel integrada).
- **Arranque:** UEFI (e BIOS legado). RAM recomendada: 4 GB+.
- O Wine não vem na ISO (poupa ~1 GB): o Lutris descarrega-o quando precisares; o Steam traz o Proton.
- Drivers NVIDIA: opcionais, depois de instalar (`gameros-drivers`).

## Estado real do projeto — ler primeiro
| Item | Estado |
|---|---|
| Estrutura, scripts de construção (`live-build`), workflow na cloud | Escrito |
| Wallpaper, logótipo, ícone, imagens da animação | Criados; wallpaper verificado visualmente |
| Animação de arranque (Plymouth) | Escrita, **não testada** |
| XFCE, dock (Plank), menu Iniciar (Whisker), blur (picom) | Escrito, **não testado** |
| Instalador sem «Apagar disco»; GRUB com deteção do Windows | Escrito, **não testado** |
| **ISO** | **Ainda não construída nem testada** |

O «Liquid Glass» é aproximado com transparência + blur do `picom`; depende da placa gráfica e não funciona em todas as VMs.

## Estrutura
```
build.sh                    constrói a ISO (build.sh deps instala as ferramentas)
live/auto/config            opções do live-build (nome, bootloaders, pt_PT, compressão xz)
live/config/package-lists   pacotes (XFCE, GameMode, Lutris...; Steam no hook 0100)
live/config/hooks/live      passos dentro da ISO (i386/Steam, Plymouth, GRUB, dock)
live/config/includes.chroot ficheiros copiados para o sistema (temas, configs, wallpaper)
tools/gerar_assets.py       gera a identidade visual
.github/workflows           construir a ISO na cloud do GitHub
docs/                       INSTALACAO.md e CONSTRUIR.md
```

## Desempenho
Sem promessas de FPS. Escolhas feitas: sem pacotes «recommends», sem meta-pacote XFCE completo, impressão/Avahi desativados, zram,
`vm.max_map_count` elevado (alguns jogos via Proton), GameMode e MangoHud. Para medir: `gameros-info`.
