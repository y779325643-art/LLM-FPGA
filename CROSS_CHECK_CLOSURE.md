# Cross-check closure record — V1.1

Source reviewed: `Cross-check.pdf`. All findings were accepted as valid interface/documentation risks and closed in the common contract, master SDS, B0–B14 SDS documents, manifests and SystemVerilog package.

## Normative decisions

1. `layer_id` is the next-consumer boundary: 0–11 are Transformer inputs, 12 is the B13 input, and `0xFF` is not applicable.
2. `ACTIVATION_ACK` means all fragments passed validation and the tensor was atomically committed. The sender remains in `SEND_WAIT_ACK` until a matching ACK.
3. `RUN`, `RESET_SESSION`, `ACTIVATION_ACK`, `TOKEN_ACK` and `CONTROL_ACK` are real message types.
4. One canonical header contains message type plus all routing, context, sequence, fragmentation, length and CRC fields.
5. Sequence scope is per `(session_id, logical_src, logical_dst, msg_type)` transaction; all fragments share the transaction sequence.
6. A single common `error_e` and CSR prefix apply to all boards.
7. LayerNorm epsilon and GPT-2 `gelu_new` constants are frozen in both package and manifest.
8. Wire addresses use logical IDs 0–14. Physical board numbers 1–15 are documentation/cabling labels only.
9. B14 waits for all fourteen B0–B13 `CONTROL_ACK` replies for RESET_SESSION and every per-token RUN before advancing.
10. CRC is CRC-32/ISO-HDLC over the canonical serialized header with `crc32=0`, followed by the current segment payload.

## Partition-wide application

- B0: TOKEN uses `layer_id=0xFF`; output activation uses 0; waits for B1 ACK. Capacity gate includes about 75.12 MiB embedding weights plus buffers/margin.
- B1–B12: Bn accepts `layer_id=n-1` and emits `n`; every receiver ACKs upstream only after atomic commit, and every sender waits for downstream ACK.
- B13: accepts `layer_id=12`; TOKEN uses `0xFF` and waits for B14 TOKEN_ACK. Capacity gate includes about 73.62 MiB LM Head weights plus buffers/margin.
- B14: maintains fourteen-board RESET/RUN ACK bitmaps and sends the token to B0 only after the barrier closes.
- System: attention performance must be measured versus token position because MAC and KV traffic grow as O(context).

## Verification performed

- 15 unique logical IDs and 15 unique physical board labels checked.
- Layer boundary chain 0 through 12 checked.
- All 15 board packages import `llm15_common_pkg`; no board-local error redefinition remains.
- All 15 manifests bind wire addressing to logical IDs and require RUN/ACK behavior.
- All 15 Word/PDF SDS documents were regenerated from the same common-contract template and visually rendered.
- HLD V1.2 was rendered page-by-page with the new normative Appendix E.

The package is ready for common-interface RTL and testbench generation. Platform resource, Fmax, power and throughput claims remain blocked until a development-board/toolchain target is fixed and measured.
