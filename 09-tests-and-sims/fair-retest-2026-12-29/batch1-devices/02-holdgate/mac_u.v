module u32(input clk, input clr, input signed [7:0] a, input signed [7:0] b, output [31:0] y);
  wire signed [15:0] p = a*b; reg [31:0] acc; wire [31:0] pe = {{ 16{p[15]} },p};
  always @(posedge clk) if (clr) acc<=0; else acc<=acc+pe; assign y=acc; endmodule
module u26(input clk, input clr, input signed [7:0] a, input signed [7:0] b, output [25:0] y);
  wire signed [15:0] p = a*b; reg [25:0] acc; wire [25:0] pe = {{ 10{p[15]} },p};
  always @(posedge clk) if (clr) acc<=0; else acc<=acc+pe; assign y=acc; endmodule
module u18(input clk, input clr, input signed [7:0] a, input signed [7:0] b, output [17:0] y);
  wire signed [15:0] p = a*b; reg [17:0] acc; wire [17:0] pe = {{ 2{p[15]} },p};
  always @(posedge clk) if (clr) acc<=0; else acc<=acc+pe; assign y=acc; endmodule
module u16(input clk, input clr, input signed [7:0] a, input signed [7:0] b, output [15:0] y);
  wire signed [15:0] p = a*b; reg [15:0] acc; wire [15:0] pe = p;
  always @(posedge clk) if (clr) acc<=0; else acc<=acc+pe; assign y=acc; endmodule
