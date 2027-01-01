module g; reg clk=0; reg [7:0] d=0; wire [7:0] q; reg [7:0] md[0:3999];
r_hold u(.clk(clk),.d(d),.q(q)); integer i,f; always #5 clk=~clk;
initial begin $dumpfile("v.vcd"); $dumpvars(0,u); $readmemh("d.hex",md); f=$fopen("o.txt","w");
for(i=0;i<4000;i=i+1) begin d=md[i]; @(posedge clk); #1; $fwrite(f,"%0d\n",q); end $fclose(f); $finish; end endmodule