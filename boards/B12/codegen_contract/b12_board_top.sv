module b12_board_top import llm15_common_pkg::*; import b12_pkg::*; (
  input logic clk,rst_n,soft_reset,
  input logic rx_valid, output logic rx_ready, input logic [STREAM_W-1:0] rx_data, input wire_header_t rx_header, input logic rx_last,
  output logic tx_valid, input logic tx_ready, output logic [STREAM_W-1:0] tx_data, output wire_header_t tx_header, output logic tx_last,
  output logic ddr_req_valid, input logic ddr_req_ready, output logic ddr_req_write, output logic [63:0] ddr_req_addr, output logic [15:0] ddr_req_len_bytes,
  output state_e state, output logic ready_for_run,busy, output error_e first_error, output logic [63:0] cycle_count,stall_count
);
  // The implementation must enforce RUN arming, atomic receive commit, CRC-32/ISO-HDLC,
  // and SEND_WAIT_ACK. It may not reinterpret physical board number as a wire ID.
endmodule
