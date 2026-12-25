`timescale 1ns/1ps
module gates_tb;
  reg a,b;
  wire a6,o6,a8,o8,ac,oc;
  wire rt,rc,an,bn;
  not (an,a),(bn,b);
  nor (rt,a,b), (rc,an,bn);
  gates dut(a,b,a,b,rt,rc,a6,o6,a8,o8,ac,oc);
  integer i;
  initial begin
    $display("AB   6T   8T   CIM   (AND OR)");
    for(i=0;i<4;i=i+1) begin
      {a,b}=i[1:0]; #1;
      if ({a6,o6,a8,o8,ac,oc} !== {3{(a & b),(a | b)}})
        $fatal(1,"truth-table mismatch");
      $display("%b%b   %b%b   %b%b   %b%b",a,b,a6,o6,a8,o8,ac,oc);
    end
    $display("PASS 24 logic checks");
  end
endmodule
