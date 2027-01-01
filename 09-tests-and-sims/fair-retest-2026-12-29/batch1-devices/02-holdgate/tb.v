module tb; reg clk=0, clr=1; reg signed [7:0] a=0,b=0; reg [7:0] ma[0:3583]; reg [7:0] mb[0:3583];
wire signed [31:0] y0; wire signed [25:0] y1; wire signed [25:0] y2; wire signed [26:0] y3;
top_int32 u0(clk,clr,a,b,y0); top_int26 u1(clk,clr,a,b,y1); mac_hg_split u2(clk,clr,a,b,y2); mac_hg_literal u3(clk,clr,a,b,y3);
integer i,f; always #5 clk=~clk;
initial begin $readmemh("a.hex",ma); $readmemh("b.hex",mb); f=$fopen("rtl_out.txt","w");
 @(posedge clk); #1; clr=0;
 for(i=0;i<3584;i=i+1) begin
   if(i%896==0 && i>0) begin clr=1; @(posedge clk); #1; clr=0; end
   a=ma[i]; b=mb[i]; @(posedge clk); #1; $fwrite(f,"%0d %0d %0d %0d\n",y0,y1,y2,y3); end
 $fclose(f); $finish; end endmodule