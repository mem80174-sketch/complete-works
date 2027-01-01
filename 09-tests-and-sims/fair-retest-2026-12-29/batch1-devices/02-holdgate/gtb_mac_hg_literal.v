module g; reg clk=0,clr=1; reg [7:0] a=0,b=0; wire signed [26:0] y; reg [7:0] ma[0:3583]; reg [7:0] mb[0:3583];
mac_hg_literal u(.clk(clk),.clr(clr),.a(a),.b(b),.y(y)); integer i,f; always #5 clk=~clk;
initial begin $dumpfile("v_mac_hg_literal.vcd"); $dumpvars(0,u); $readmemh("a.hex",ma); $readmemh("b.hex",mb); f=$fopen("gu_mac_hg_literal.txt","w"); @(posedge clk); #1; clr=0;
for(i=0;i<896;i=i+1) begin a=ma[i]; b=mb[i]; @(posedge clk); #1; $fwrite(f,"%0d\n",y); end $fclose(f); $finish; end endmodule