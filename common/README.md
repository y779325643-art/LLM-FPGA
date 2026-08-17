# LLM 15-board normative common contract (V1.1)

Read this directory before any board SDS. `llm15_common_pkg.sv` is the single source of truth for message types, the complete wire header, error numbers, common CSR offsets and numerical constants. A board package may import these definitions but must not redefine them.

`layer_id` means the **next consumer boundary**: 0..11 are Transformer Layer 0..11 inputs, 12 is the B13 Final-LN/LM-Head input, and 0xFF means not applicable. Wire IDs are logical B0..B14 = 0..14; physical board numbers 1..15 are documentation/cabling labels only.

For every token, B14 arms B0..B13 with RUN and waits for all fourteen CONTROL_ACK replies before sending TOKEN to B0. ACTIVATION_ACK is emitted only after complete validation and atomic receive-buffer commit; the sender remains in SEND_WAIT_ACK until a matching ACK arrives.

An FP16[768] activation is 1536 bytes and uses exactly two segments (1024 + 512). Sequence scope and CRC-32/ISO-HDLC coverage are frozen in the system manifest. LayerNorm epsilon and GPT-2 gelu_new constants are also frozen there and in the package.

B0 and B13 require external memory capacity for about 75.12 MiB and 73.62 MiB of local weights respectively, plus buffers/margin. Attention cost and KV traffic grow with token position, so performance reports must sweep context length.
