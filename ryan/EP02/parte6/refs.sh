for pair in 3:0:10 3:1:11 3:2:12 3:3:13 2:0:14 2:2:15 2:3:16 4:1:17 4:3:18 4:6:19 5:0:20 5:4:21 5:5:22 5:11:23 4:7:24 5:3:25 4:5:26; do
 IFS=: read -r p s d <<< "$pair"
 root="../p$p"; if ! test -d "$root";then root="../parte$p";fi
 cp "$root/$s.png" "$d.png"
done
if test -f ../prod/arte/Combate.webp; then cp ../prod/arte/Combate.webp guardiao.webp;else cp ../arte/Combate.webp guardiao.webp;fi
