package b14_pkg;
  import llm15_common_pkg::*;
  parameter logic [7:0] LOGICAL_BOARD_ID=8'd14;
  parameter int unsigned PHYSICAL_BOARD_NUMBER=15; // documentation/cabling only
  parameter logic [7:0] LAYER_ID_IN=LAYER_ID_NA;
  parameter logic [7:0] LAYER_ID_OUT=LAYER_ID_NA;
  typedef enum logic [3:0] {ST_RESET,ST_DISCOVER,ST_CONFIG,ST_LOAD,ST_READY,ST_RECV,ST_COMPUTE,ST_SEND_WAIT_ACK,ST_ERROR} state_e;
  // msg_type_e, error_e, wire_header_t, ACK flags, CSR offsets and numeric constants
  // are imported from llm15_common_pkg and MUST NOT be redefined here.
endpackage
