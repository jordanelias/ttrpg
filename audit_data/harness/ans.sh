#!/bin/sh
# ans.sh GAMEDIR N "1,2,3" "why" -- answer one stop of a hand-played seat; always asks to be stopped at the next opening
printf '{"pick":[%s],"halt":true,"why":"%s"}' "$3" "$4" > "$1/a.tmp" && mv "$1/a.tmp" "$1/answer_$(printf %02d $2).json"
