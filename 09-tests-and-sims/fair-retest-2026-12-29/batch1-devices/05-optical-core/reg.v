
module r_plain(input clk, input [7:0] d, output reg [7:0] q); always @(posedge clk) q<=d; endmodule
module r_hold(input clk, input [7:0] d, output reg [7:0] q); always @(posedge clk) if (d!=q) q<=d; endmodule
module r_en(input clk, input en, input [7:0] d, output reg [7:0] q); always @(posedge clk) if (en) q<=d; endmodule
