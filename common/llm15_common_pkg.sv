package llm15_common_pkg;
  parameter int unsigned D_MODEL=768,D_FFN=3072,N_HEADS=12,HEAD_DIM=64,N_LAYERS=12,MAX_CONTEXT=1024,VOCAB_SIZE=50257,STREAM_W=64;
  parameter logic [31:0] WIRE_MAGIC=32'h4C4C4D31; // "LLM1"
  parameter logic [7:0] PROTOCOL_MAJOR=8'd1, PROTOCOL_MINOR=8'd1;
  parameter logic [7:0] LOGICAL_HOST=8'hFE, LOGICAL_BROADCAST=8'hFF, LAYER_ID_NA=8'hFF;
  parameter logic [7:0] FORMAT_FP16_DENSE=8'd0;
  parameter logic [31:0] LN_EPSILON_FP32=32'h3727C5AC;
  parameter logic [31:0] GELU_HALF_FP32=32'h3F000000, GELU_SQRT_2_OVER_PI_FP32=32'h3F4C422A, GELU_CUBIC_FP32=32'h3D372713;

  typedef enum logic[3:0] {
    MSG_DISCOVER=4'd0, MSG_CONFIG=4'd1, MSG_LOAD=4'd2, MSG_RESET_SESSION=4'd3,
    MSG_RUN=4'd4, MSG_TOKEN=4'd5, MSG_ACTIVATION=4'd6, MSG_ACTIVATION_ACK=4'd7,
    MSG_TOKEN_ACK=4'd8, MSG_CONTROL_ACK=4'd9, MSG_STATUS=4'd10, MSG_ERROR=4'd11,
    MSG_LOG=4'd12, MSG_STOP=4'd13
  } msg_type_e;

  typedef enum logic[4:0] {
    ERR_NONE=5'd0, ERR_BAD_MAGIC=5'd1, ERR_BAD_VERSION=5'd2, ERR_BAD_MSG_TYPE=5'd3,
    ERR_BAD_HEADER=5'd4, ERR_BAD_LOGICAL_ID=5'd5, ERR_BAD_LAYER=5'd6, ERR_BAD_FORMAT=5'd7,
    ERR_BAD_LENGTH=5'd8, ERR_BAD_CRC=5'd9, ERR_BAD_SEQUENCE=5'd10, ERR_BAD_SEGMENT=5'd11,
    ERR_CONTEXT_RANGE=5'd12, ERR_WEIGHT_NOT_READY=5'd13, ERR_MODEL_HASH=5'd14,
    ERR_RUN_NOT_ARMED=5'd15, ERR_ACK_TIMEOUT=5'd16, ERR_DDR=5'd17,
    ERR_NUMERIC=5'd18, ERR_TIMEOUT=5'd19, ERR_INTERNAL=5'd20
  } error_e;

  localparam logic [11:0] FLAG_ACK_ACCEPTED=12'h001, FLAG_ACK_REJECTED=12'h002;
  // Multi-byte fields are serialized network-byte-order. CRC uses the serialized bytes.
  typedef struct packed {
    logic [31:0] magic;
    logic [7:0] protocol_major, protocol_minor;
    msg_type_e msg_type;
    logic [11:0] flags;
    logic [7:0] logical_src, logical_dst;
    logic [15:0] session_id, token_pos;
    logic [7:0] layer_id, format;
    logic [15:0] sequence, segment_index, segment_count, payload_bytes, element_count;
    logic [31:0] crc32;
  } wire_header_t;

  // Common CSR prefix is identical on every board; role-specific CSRs start at 16'h0100.
  localparam logic [15:0] CSR_ID_VERSION=16'h0000, CSR_CAPABILITY=16'h0004,
    CSR_CONTROL=16'h0008, CSR_STATUS=16'h000C, CSR_FIRST_ERROR=16'h0010,
    CSR_SESSION_ID=16'h0014, CSR_TOKEN_POS=16'h0018, CSR_MODEL_HASH32=16'h001C,
    CSR_WEIGHT_CRC32=16'h0020, CSR_TIMEOUT_CYCLES=16'h0024, CSR_CYCLE_LO=16'h0028,
    CSR_CYCLE_HI=16'h002C, CSR_STALL_LO=16'h0030, CSR_STALL_HI=16'h0034,
    CSR_RX_TX_COUNT=16'h0038, CSR_DEBUG_STAGE=16'h003C, CSR_ROLE_BASE=16'h0100;
endpackage
