module f1(input clk, input clr, input signed [7:0] a, input signed [7:0] b, output reg signed [25:0] y);
  always @(posedge clk) if (clr) y<=0; else y<=y+a*b;
endmodule
module f2(input clk, input clr, input signed [7:0] a, input signed [7:0] b, output signed [25:0] y);
  wire signed [15:0] p = a*b;
  reg [25:0] acc;
  wire [25:0] pe = {{10{p[15]}},p};
  always @(posedge clk) if (clr) acc<=0; else acc<=acc+pe;
  assign y=acc;
endmodule
module f3(input clk, input clr, input signed [7:0] a, input signed [7:0] b, output signed [25:0] y);
  wire signed [15:0] p = a*b;
  wire signed [25:0] pe = p;
  reg signed [7:0] acc; reg [17:0] buc;
  wire [18:0] bs = {1'b0,buc}+{1'b0,pe[17:0]};
  wire [25:0] n = {acc+pe[25:18]+bs[18], bs[17:0]};
  always @(posedge clk) if (clr) begin acc<=0; buc<=0; end else begin buc<=n[17:0]; acc<=n[25:18]; end
  assign y={acc,buc};
endmodule
