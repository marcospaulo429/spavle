#!/bin/bash
# Demos do experimento 6 (LIBERO-90, sala de estar, cena 2), revisao fixa.
cd "$(dirname "$0")/.."; for o in alphabet_soup butter milk orange_juice tomato_sauce; do
curl -sSfL --retry 5 -C - -o dados/libero/libero_90/LIVING_ROOM_SCENE2_pick_up_the_${o}_and_put_it_in_the_basket_demo.hdf5 "https://huggingface.co/datasets/yifengzhu-hf/LIBERO-datasets/resolve/f13aa24a3da8c43c7225569f28c562979fa0e35a/libero_90/LIVING_ROOM_SCENE2_pick_up_the_${o}_and_put_it_in_the_basket_demo.hdf5" & done
F=0; for j in $(jobs -p); do wait $j || F=1; done; [ $F = 0 ] && echo BAIXOU || echo "FALHA download"
