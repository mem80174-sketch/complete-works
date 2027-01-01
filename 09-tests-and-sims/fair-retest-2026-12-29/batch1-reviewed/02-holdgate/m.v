module s8_22(input clk,input clr,input signed [7:0] a,input signed [7:0] c,output [21:0] y);
wire signed [15:0] p=a*c; reg [21:0] acc; wire [21:0] pe={{6{p[15]}},p};
always @(posedge clk) if(clr) acc<=0; else acc<=acc+pe; assign y=acc; endmodule
module h8_22(input clk,input clr,input signed [7:0] a,input signed [7:0] c,output [21:0] y);
wire signed [15:0] p=a*c; wire [21:0] pe={{6{p[15]}},p};
reg [7:0] acc; reg [13:0] buc; wire [14:0] bs={1'b0,buc}+{1'b0,pe[13:0]};
always @(posedge clk) if(clr) begin acc<=0;buc<=0;end else begin buc<=bs[13:0]; acc<=acc+pe[21:14]+bs[14]; end
assign y={acc,buc}; endmodule
module s4_14(input clk,input clr,input signed [3:0] a,input signed [3:0] c,output [13:0] y);
wire signed [7:0] p=a*c; reg [13:0] acc; wire [13:0] pe={{6{p[7]}},p};
always @(posedge clk) if(clr) acc<=0; else acc<=acc+pe; assign y=acc; endmodule
module h4_14(input clk,input clr,input signed [3:0] a,input signed [3:0] c,output [13:0] y);
wire signed [7:0] p=a*c; wire [13:0] pe={{6{p[7]}},p};
reg [3:0] acc; reg [9:0] buc; wire [10:0] bs={1'b0,buc}+{1'b0,pe[9:0]};
always @(posedge clk) if(clr) begin acc<=0;buc<=0;end else begin buc<=bs[9:0]; acc<=acc+pe[13:10]+bs[10]; end
assign y={acc,buc}; endmodule
module s8_26(input clk,input clr,input signed [7:0] a,input signed [7:0] c,output [25:0] y);
wire signed [15:0] p=a*c; reg [25:0] acc; wire [25:0] pe={{10{p[15]}},p};
always @(posedge clk) if(clr) acc<=0; else acc<=acc+pe; assign y=acc; endmodule
module h8_26(input clk,input clr,input signed [7:0] a,input signed [7:0] c,output [25:0] y);
wire signed [15:0] p=a*c; wire [25:0] pe={{10{p[15]}},p};
reg [7:0] acc; reg [17:0] buc; wire [18:0] bs={1'b0,buc}+{1'b0,pe[17:0]};
always @(posedge clk) if(clr) begin acc<=0;buc<=0;end else begin buc<=bs[17:0]; acc<=acc+pe[25:18]+bs[18]; end
assign y={acc,buc}; endmodule
