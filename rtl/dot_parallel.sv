// Capture all inputs on acceptance. Remove the pending marker when ready.
module dot_parallel (
    input  logic clk, reset,
    input  logic req_valid,
    output logic req_ready,
    input  logic [31:0] activations, weights,
    input  logic weight_load,
    output logic resp_valid,
    input  logic resp_ready,
    output logic signed [10:0] result
);
    initial $fatal(1, "STUDENT_RTL_PENDING");
endmodule
