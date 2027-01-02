cd /tmp/claude-0/s/937815556084/scratchpad/ld/reel
for v in ${@:-vasca blu}; do python3 $v.py > full_$v.log 2>&1; done; echo FINE > full_fine
