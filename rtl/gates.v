// Logical abstraction. a6,b6,a8,b8 are sensed operands.
// Shared RBLs are the evaluated results for two distinct data encodings.
module gates(input a6,b6,a8,b8, rbl_true,rbl_complement,
             output and6,or6,and8,or8,cim_and,cim_or);
  wire n6,r6,n8,r8;
  nand (n6,a6,b6), (n8,a8,b8);
  nor (r6,a6,b6), (r8,a8,b8);
  not (and6,n6), (or6,r6), (and8,n8), (or8,r8), (cim_or,rbl_true);
  buf (cim_and,rbl_complement);
endmodule
