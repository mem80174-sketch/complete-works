module mac_std #(parameter W=32)(input clk, input clr, input signed [7:0] a, input signed [7:0] b, output signed [W-1:0] y);
  wire signed [15:0] p = a*b;
  reg signed [W-1:0] acc;
  always @(posedge clk) if (clr) acc<=0; else acc<=acc+p;
  assign y=acc;
endmodule

// HoldGate, minimal split form: 8-bit accumulator plus 18-bit bucket, carry on overflow of the bucket
module mac_hg_split(input clk, input clr, input signed [7:0] a, input signed [7:0] b, output signed [25:0] y);
  wire signed [15:0] p = a*b;
  wire signed [25:0] pe = p;
  reg signed [7:0] acc;
  reg [17:0] buc;
  wire [18:0] bs = {1'b0,buc}+{1'b0,pe[17:0]};
  always @(posedge clk) if (clr) begin acc<=0; buc<=0; end
  else begin buc<=bs[17:0]; acc<=acc+pe[25:18]+bs[18]; end
  assign y={acc,buc};
endmodule

// HoldGate, literal form from the description: round raw to the grid, add remainder to a signed bucket,
// release one quantum when |bucket| >= step, exact flush = acc*step + bucket
module mac_hg_literal(input clk, input clr, input signed [7:0] a, input signed [7:0] b, output signed [26:0] y);
  wire signed [15:0] p = a*b;
  reg signed [8:0] acc;
  reg signed [19:0] buc;
  wire signed [27:0] raw = ($signed({{19{acc[8]}},acc}) <<< 18) + p;
  wire signed [27:0] qv = (raw + 28'sd131072) >>> 18;
  wire signed [27:0] rem = raw - (qv <<< 18);
  wire signed [27:0] nb = buc + rem;
  wire pos = nb >= 28'sd262144;
  wire neg = nb <= -28'sd262144;
  always @(posedge clk) if (clr) begin acc<=0; buc<=0; end
  else begin
    acc <= qv[8:0] + (pos ? 9'sd1 : 9'sd0) - (neg ? 9'sd1 : 9'sd0);
    buc <= nb - (pos ? 28'sd262144 : 28'sd0) + (neg ? 28'sd262144 : 28'sd0);
  end
  assign y = ($signed({{18{acc[8]}},acc}) <<< 18) + buc;
endmodule

module top_int32(input clk, input clr, input signed [7:0] a, b, output signed [31:0] y); mac_std #(.W(32)) u(.*); endmodule
module top_int26(input clk, input clr, input signed [7:0] a, b, output signed [25:0] y); mac_std #(.W(26)) u(.*); endmodule
