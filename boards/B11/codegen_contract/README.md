# B11 Transformer_L10 coding contract

Normative order: common/llm15_common_pkg.sv, common manifests, this board SDS, then this package/top. Implement gates sequentially. Start with unit_test profile; production elaboration does not authorize timing/resource claims. Enforce RUN ACK barrier, atomic receive commit, matching ACTIVATION_ACK, canonical sequence/CRC and logical IDs. Do not handwrite vendor DDR/Ethernet/clock/floating-point IP.
