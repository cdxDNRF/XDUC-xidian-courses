
module FTEST2 (BCLK, TCLK, CLR, CL, SPUL, START, EEND, SEL, DATA);
	input BCLK; // 标准频率时钟信号，可来自锁相环，频率越高频率测试精度越高
	input TCLK, CLR;// 被测信号输入端/系统清0端，也是脉宽采样启动控制端
	input CL;   // 当SPUL为高电平时，CL为预置门控信号，用于测频计数的时间控制
// 当SPUL为低电平时，CL为测脉宽控制信号，CL高电平时测高电平脉宽
// 而当CL为低电平时，测低电平脉宽。
	input SPUL;   // 测频或测脉宽控制
	output START, EEND; //起始计数标志信号/由低电平变到高电平时指示脉宽计数结束  
	input[2:0] SEL; // 数据读出选通控制
  	output[7:0] DATA; // 8位数据读出
	reg[31:0] BZQ, TSQ ;    	reg ENA ;   	wire PUL;  
	wire MA, EEND, START, BENA; 	wire CLK1, CLK2, CLK3; 
	reg Q1, Q2, Q3;  wire[1:0] SS; 
	always @(posedge BCLK or posedge CLR)	begin     // 标准频率测试计数器
		     if ( CLR==1'b1) 	BZQ <= {32{1'b0}} ;	
	  else  if (BENA==1'b1)   BZQ <= BZQ + 1 ; end 
	always @(posedge TCLK or posedge CLR )	begin : TF
		      if (CLR == 1'b1) 	TSQ <= {32{1'b0}} ;	
	  else  if (ENA == 1'b1)	TSQ <= TSQ + 1 ; end 
	always @(posedge TCLK or posedge CLR)	begin 
	          if (CLR==1'b1) 	ENA<=1'b0;  else  ENA<=CL ;	end 
	always @(posedge CLK1 or posedge CLR)	begin 
			  if (CLR==1'b1)  Q1<=1'b0; 	else  Q1<=1'b1 ; end 
	always @(posedge CLK2 or posedge CLR)	begin 
			if (CLR==1'b1) 	Q2<=1'b0 ; else  Q2<=1'b1 ;	end 
	always @(posedge CLK3 or posedge CLR)	begin 
			if (CLR==1'b1) Q3<=1'b0 ;	else  Q3<=1'b1 ; end 
assign MA = (TCLK & CL)|~(TCLK | CL) ;  // 测脉宽逻辑
	assign CLK1 = ~MA ;		 assign CLK2 = MA & Q1 ;
	assign CLK3 = ~CLK2 ;	 assign SS = {Q2, Q3} ;
// 当SS=“10”时，PUL高电平，允许标准计数器计数，
	assign PUL=(SS==2'b10) ? 1'b1 : 1'b0; 
//  EEND为低电平时，表示正在计数，由低电平变到高电平0时，
// 表示计数结束，可以从标准计数器中读数据了
	assign EEND = (SS == 2'b11) ? 1'b1 : 1'b0 ;
	assign BENA = (SPUL == 1'b1) ? ENA : (SPUL == 1'b0) ? PUL : PUL ;
// 标准计数器时钟使能控制信号，当SPUL为1时，测频率
// 当SPUL为0时，测脉宽和占空比
	assign START = ENA ;
	assign DATA=(SEL==3'b000) ? BZQ[7:0]  : (SEL==3'b001) ? BZQ[15:8] :
		          (SEL==3'b010) ? BZQ[23:16]: (SEL==3'b011) ? BZQ[31:24]: 
		          (SEL==3'b100) ? TSQ[7:0]  : (SEL==3'b101) ? TSQ[15:8] : 
		          (SEL==3'b110) ? TSQ[23:16]: (SEL==3'b111) ? TSQ[31:24]: 
		            TSQ[31:24] ;
endmodule
