module g; reg clk=0,en=0; reg [7:0] d=0; wire [7:0] q; reg [7:0] md[0:4095]; reg me[0:4095];
r_en u(.clk(clk),.d(d),.q(q),.en(en)); integer i,f; always #5 clk=~clk;
initial begin $dumpfile("v.vcd"); $dumpvars(0,u); $readmemh("d.hex",md); $readmemh("e.hex",me); f=$fopen("o_r_en.txt","w");
for(i=0;i<4096;i=i+1) begin d=md[i]; en=me[i]; @(posedge clk); #1; $fwrite(f,"%0d\n",q); end $fclose(f); $finish; end endmodule