module d26(input clk, input clr, input signed [7:0] a, input signed [7:0] b, output signed [25:0] y);
  wire signed [15:0] p = a*b;
  reg signed [25:0] acc;
  always @(posedge clk) if (clr) acc<=0; else acc<=acc+p;
  assign y=acc;
endmodule
module d26b(input clk, input clr, input signed [7:0] a, input signed [7:0] b, output signed [25:0] y);
  wire signed [15:0] p = a*b;
  wire signed [25:0] pe = p;
  reg signed [25:0] acc;
  always @(posedge clk) if (clr) acc<=0; else acc<=acc+pe;
  assign y=acc;
endmodule
