# Kindelia #338: inclusion versus execution fixture

This offline regression fixture exercises the unmodified C executor from
`ff64423d2d7303c45a91d9140446209c4b3cb2ed`. It does not start a node,
open network sockets, or use real keys or funds. It does not implement a
state commitment or test witness verification.

With Bash, Git, tar and a C compiler on Linux, run from this directory:

```sh
bash reproduce.sh /path/to/Kindelia
```

Use any local Kindelia checkout containing that commit; the script takes
the source from the pinned commit, not the working tree. Set `CC` if needed.

Expected output:

```text
A1 tx_bytes=1435 size=2048 work_limit=4194304 legs=10,20 fee=7 rotated=1
B2 reorg depth=1 legs=0,0 original_fee_restored=7 original_key_restored=1
B3 same_tx_included=1 execution_failed=1 legs=0,0 fee=7 rotated=1 why=second has no arm for -
B5 two_descendants=1 canonical_effect=failed
```

The signed transaction executes both transfers at height 1 on the first
branch. The winning branch includes the same transaction at height 3,
after its height bound. The second leg fails, so neither transfer persists.
The fee and key rotation persist. Two more blocks extend the winning
branch. They confirm inclusion, not successful execution.
