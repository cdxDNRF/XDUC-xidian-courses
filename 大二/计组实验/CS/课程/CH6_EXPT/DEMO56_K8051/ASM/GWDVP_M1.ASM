 ; 2005-12-22 'LCD

         RS	EQU	P3.0
         RW	EQU	P3.1
         E	EQU	P3.2
         DAT	EQU	30H
         DAT1	EQU	31H

          ORG    0000H
          MOV    SP,#60H
          MOV	 DAT,#01H      ; CLEAR 液晶显示初始化
	  LCALL	 ENABLE        ; 如果使用LCD液晶显示,在程序开头必须加上这句
          LCALL  DISP3
          MOV	 DAT,#01H      ; CLEAR
	  LCALL	 ENABLE
          MOV   R5,#80H
          MOV   DPTR,#KONX
          LCALL FB6
          MOV    DPTR,#TC1
          MOV    R5,#0C0H
          LCALL  FB1

          MOV	 DAT,#0CH   ; 关闭光标
	  LCALL	 ENABLE
          MOV    7AH,#00H
          MOV    7BH,#00H
          MOV    7CH,#00H
          MOV    7DH,#00H

KKE1:     LCALL KKEYI       ;键盘信号搜索
 KCACOM:  LCALL KCOM1    ;  A > 9 执行键盘命令
          LJMP  KKE1
     ;lllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllll
     ;LLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLL
KCOM1:  CJNE   A,#00H,KN88 ;     键1 (04): ---------------------------(1)
        MOV	 DAT,#01H      ; CLEAR 液晶显示初始化
        LCALL	 ENABLE
        MOV    A,#46H
        MOV    B,#81H
        LCALL  DISP2
        MOV    A,#3AH
        MOV    B,#82H
        LCALL  DISP2

        MOV    A,7AH
        INC    A
        ANL    A,#0FH
        MOV    7AH,A
        ADD    A,7BH
        MOV    P0,A

        MOV    A,7AH
        ANL    A,#0FH
        LCALL  ASC1
        MOV    B,#85H
        LCALL  DISP2

        MOV    A,7BH
        SWAP   A
        ANL    A,#0FH
        LCALL  ASC1
        MOV    B,#84H
        LCALL  DISP2
        RET


;UUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUU  键2(K05) LLLLLLLLLLLLLLLLLLLLLLLLUUUUUUUUUUUUUUUUUUU UUUUKKKKKKKKKKKKKKKK
KNJ99:    LJMP   MMKL
KN88:     CJNE   A,#01H,KNJ99 ; ----------------(2)
        MOV	 DAT,#01H      ; CLEAR 液晶显示初始化
        LCALL	 ENABLE
        MOV    A,#46H
        MOV    B,#81H
        LCALL  DISP2
        MOV    A,#3AH
        MOV    B,#82H
        LCALL  DISP2

        MOV    A,7BH
        SWAP   A
        INC    A
        ANL    A,#0FH
        SWAP   A
        MOV    7BH,A
        MOV    A,7AH
        ADD    A,7BH
        MOV    P0,A

        MOV    A,7AH
        ANL    A,#0FH
        LCALL  ASC1
        MOV    B,#85H
        LCALL  DISP2

        MOV    A,7BH
        SWAP   A
        ANL    A,#0FH
        LCALL  ASC1
        MOV    B,#84H
        LCALL  DISP2
        RET



 ; LLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLL 键3(K06) JJJJJJJJJJJJJJJJJJJLLLLLLLLLLLLLLLLLLL
 KAAN7:   LJMP   KAAN   ;
MMKL  :   CJNE  A,#02H,KAAN7
        MOV	 DAT,#01H      ; CLEAR 液晶显示初始化
        LCALL	 ENABLE

        MOV    A,#50H
        MOV    B,#0C1H
        LCALL  DISP2
        MOV    A,#3AH
        MOV    B,#0C2H
        LCALL  DISP2

        MOV    A,7CH
        INC    A
        ANL    A,#0FH
        MOV    7CH,A
        ADD    A,7DH
        MOV    P2,A

        MOV    A,7CH
        ANL    A,#0FH
        LCALL  ASC1
        MOV    B,#0C5H
        LCALL  DISP2

        MOV    A,7DH
        SWAP   A
        ANL    A,#0FH
        LCALL  ASC1
        MOV    B,#0C4H
        LCALL  DISP2
        RET


          ;--------------------------------------------------------------------------------------------------------------

  ;PPPPPPPPPPPPPPPPPPPPPPPPPPPPPLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLL 键4(K07) SSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSS
 KBBN:    LJMP   KBBN3
 KAAN:    CJNE   A,#03H,KBBN     ;
        MOV	 DAT,#01H      ; CLEAR 液晶显示初始化
        LCALL	 ENABLE
        MOV    A,#50H
        MOV    B,#0C1H
        LCALL  DISP2
        MOV    A,#3AH
        MOV    B,#0C2H
        LCALL  DISP2

        MOV    A,7DH
        SWAP   A
        INC    A
        ANL    A,#0FH
        SWAP   A
        MOV    7DH,A
        MOV    A,7CH
        ADD    A,7DH
        MOV    P2,A

        MOV    A,7CH
        ANL    A,#0FH
        LCALL  ASC1
        MOV    B,#0C5H
        LCALL  DISP2

        MOV    A,7DH
        SWAP   A
        ANL    A,#0FH
        LCALL  ASC1
        MOV    B,#0C4H
        LCALL  DISP2
        RET

  ;JJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJ  键5(K14)  KKKKKKKKKKKKKKKKKKKKKKKKKKKKJJJJJJJJJJJJJJJ
 KDDN :   LJMP  KDDN7
 KBBN3:   CJNE  A,#04H,KDDN   ;   键5仅
        MOV	 DAT,#01H      ; CLEAR 液晶显示初始化
        LCALL	 ENABLE
        MOV    A,#4BH
        MOV    B,#80H
        LCALL  DISP2        ;
        MOV    A,#31H
        MOV    B,#81H
        LCALL  DISP2
        MOV    A,#34H
        MOV    B,#82H
        LCALL  DISP2
          RET



   ;LLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLL  键6(K15)  LLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLL
KEEN:     LJMP  KEEN8
OTHB:     RET
KDDN7:    CJNE  A,#05H,KEEN    ; 键6
        MOV	 DAT,#01H      ; CLEAR 液晶显示初始化
        LCALL	 ENABLE
        MOV    A,#4BH
        MOV    B,#80H
        LCALL  DISP2        ;
        MOV    A,#31H
        MOV    B,#81H
        LCALL  DISP2
        MOV    A,#35H
        MOV    B,#82H
        LCALL  DISP2

          RET


   ; JJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJ  键7(K16)  KKKKKKKKKKKKKKKKKKKKKKKKKKKKJJJJJJJJJJJJJJJJJJJJJJJJ

 KEEN8:   CJNE  A,#06H,KFFN
        MOV	 DAT,#01H      ; CLEAR 液晶显示初始化
        LCALL	 ENABLE
        MOV    A,#4BH
        MOV    B,#80H
        LCALL  DISP2        ;
        MOV    A,#31H
        MOV    B,#81H
        LCALL  DISP2
        MOV    A,#36H
        MOV    B,#82H
        LCALL  DISP2
          RET


;LLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLL 键8(K17) LLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLL

KFFN:     CJNE  A,#07H,KF8                    ; 键8控制
        MOV	 DAT,#01H      ; CLEAR 液晶显示初始化
        LCALL	 ENABLE
        MOV    A,#4BH
        MOV    B,#80H
        LCALL  DISP2        ;
        MOV    A,#31H
        MOV    B,#81H
        LCALL  DISP2
        MOV    A,#37H
        MOV    B,#82H
        LCALL  DISP2
         RET
;LLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLL
   KF8:   CJNE  A,#08H,KF9                 ; 键9(K24)控制
        MOV	 DAT,#01H      ; CLEAR 液晶显示初始化
        LCALL	 ENABLE
        MOV    A,#4BH
        MOV    B,#80H
        LCALL  DISP2        ;
        MOV    A,#32H
        MOV    B,#81H
        LCALL  DISP2
        MOV    A,#34H
        MOV    B,#82H
        LCALL  DISP2
          RET

  KF9:    CJNE  A,#09H,KF10         ; 键10(K25)控制
        MOV	 DAT,#01H      ; CLEAR 液晶显示初始化
        LCALL	 ENABLE
        MOV    A,#4BH
        MOV    B,#80H
        LCALL  DISP2        ;
        MOV    A,#32H
        MOV    B,#81H
        LCALL  DISP2
        MOV    A,#35H
        MOV    B,#82H
        LCALL  DISP2
          RET

  KF10:   CJNE  A,#0AH,KF11           ; 键11(K26)控制
        MOV	 DAT,#01H      ; CLEAR 液晶显示初始化
        LCALL	 ENABLE
        MOV    A,#4BH
        MOV    B,#80H
        LCALL  DISP2        ;
        MOV    A,#32H
        MOV    B,#81H
        LCALL  DISP2
        MOV    A,#36H
        MOV    B,#82H
        LCALL  DISP2
          RET

  KF11:   CJNE  A,#0BH,KF12             ; 键12(K27)控制
        MOV	 DAT,#01H      ; CLEAR 液晶显示初始化
        LCALL	 ENABLE
        MOV    A,#4BH
        MOV    B,#80H
        LCALL  DISP2        ;
        MOV    A,#32H
        MOV    B,#81H
        LCALL  DISP2
        MOV    A,#37H
        MOV    B,#82H
        LCALL  DISP2
          RET

  KF12:   CJNE  A,#0CH,KF13              ; 键13(K34)控制
          LCALL  CLR88
          MOV	 DAT,#01H      ; CLEAR
	  LCALL	 ENABLE
                            ;  -----------------------------------------------测频率-------------------------------------
          MOV    DPTR,#FN_A             ;以上程序显示液晶设置
          MOV    R5,#80H
          LCALL  FCN9

   RRRV:  LCALL  TESTF          ; 测频率子程序
          LCALL  TESTFF         ; 数据显示调整子程序

          SJMP   RRRV

  KF14A:  LJMP   KF14
  KF13:   CJNE  A,#0DH,KF14A             ; 键14(K35)控制
          MOV	DAT,#01H      ; CLEAR
	  LCALL	ENABLE

  RRRC:   MOV    DPTR,#FN_B
          MOV    R5,#81H
          LCALL  FCN9
          MOV    0BH,#00H
          MOV    0AH,#00H
          LCALL  WITH            ; 测脉宽子程序
          LCALL  TESTPW          ; 数据显示调整子程序
          SJMP   RRRC
          RET


  KF14:   CJNE  A,#0EH,KF15             ; 键15(K36)控制
          MOV	DAT,#01H      ; CLEAR
	  LCALL	ENABLE
          MOV    DPTR,#FN_C
          MOV    R5,#81H
          LCALL  FCN9
          MOV    0BH,#00H
          MOV    0AH,#00H
RRRN:     LCALL  RATO             ; 测占空比子程序
          LCALL  TESTD            ; 数据显示调整子程序
          SJMP   RRRN

  KF15:                                ; 键16(K37)控制
          MOV    A,#49H
          MOV    B,#80H
          LCALL  DISP2
          MOV    A,#43H
          MOV    B,#80H
          LCALL  DISP2
          LJMP   CCC
          RET
          RET

;LLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLL
;
;KKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKK
  DIVD1:  NOP             ; 2N BYTE / N BYTE = N BYTE ,HERE N=3 IN 31H
	  MOV	30H,#0CH  ; (4A,4B,4C,4D,4E,4FH)/(5D,5E,5FH)=(4D,4E,4FH)
	  MOV	31H,#06H  ; 除法程序，30H放置被除数字节数，31H放置除数字节数
  DIVPP:  MOV	A,AD1
	  MOV	R2,A
	  RL	A
	  RL	A
	  RL	A
	  MOV	R3,A
	  CLR	0F0H
	  CLR	C
	  MOV	A,#ADA
	  SUBB	A,R2
	  MOV	AD3,A
	  MOV	R1,#ADB
 DIVMB2B: MOV	A,@R1
	  JNZ	DIVM2B
	  DEC	R1
	  DJNZ	R2,DIVMB2B
	  SETB	0F0H
	  RET
 DIVM2B:  MOV	R2,AD1
	  MOV	R1,#ADB
	  MOV	R0,AD3
 DIVM2L:  MOV	A,@R0
	  SUBB	A,@R1
	  DEC	R0
	  DEC	R1
	  DJNZ	R2,DIVM2L
	  JNC	DIVM20
 DIVM2D:  LCALL SHIL1
	  JC	DIVM2S
 DIVM2C:  MOV	R0,AD3
	  MOV	R1,#ADB
	  MOV	R2,AD1
 DIVM2CL: MOV	A,@R0
	  SUBB	A,@R1
	  DEC	R0
	  DEC	R1
	  DJNZ	R2,DIVM2CL
	  JC	DIVM2E
 DIVM2S:  INC	ADA
	  MOV	R2,AD1
	  MOV	R0,AD3
	  MOV	R1,#ADB
	  LCALL SUBMBB
 DIVM2E:  DJNZ	R3,DIVM2D
	  RET
 DIVM20:  SETB	0F0H
	  RET
	  DB	  02H,12H

  SHIL1:  MOV	R2,AD0
	  MOV	R0,#ADA
 SHIL1B:  CLR	C
 SHILL:   MOV	A,@R0
	  RLC	A
	  MOV	@R0,A
	  DEC	R0
	  DJNZ	R2,SHILL
	  RET


 SUBMBB:  CLR	C
 SUBMB1:  MOV	A,@R0
	  SUBB	A,@R1
	  MOV	@R0,A
	  DEC	R0
	  DEC	R1
	  DJNZ	R2,SUBMB1
	  RET

   AD0	  EQU	30H
   AD1	  EQU	31H
   AD2	  EQU	32H
   AD3	  EQU	33H
   AD4	  EQU	34H
   AD5	  EQU	35H
   AD6	  EQU	36H
   ADA	  EQU	4FH
   ADB	  EQU	5FH
   ADC	  EQU	4DH
   ADDV	  EQU	5DH


  MULNM:  NOP             ; N BYTES X M BYTES = N+M BYTES HERE N=3;M=3
	  MOV	30H,#06H  ; (4D,4E,4FH)*(5D,5E,5FH)=(5A--5FH)
	  MOV	31H,#06H  ; 乘法程序，30H放置被乘数字节数，31H放置乘数字节数
MULTT:	  MOV	A,AD0
	  MOV	R3,AD1
	  MOV	R2,A
	  ADD	A,R3
	  INC	A
	  MOV	AD2,A
	  MOV	A,#ADB
	  CLR	C
	  SUBB	A,R3
	  MOV	AD6,A
	  MOV	R1,A
	  SUBB	A,R2
	  MOV	AD5,A
	  INC	R2
 MULNMZ:  MOV	@R1,#00H
	  DEC	R1
	  DJNZ	R2,MULNMZ
 MULNMB:  MOV	R2,AD0
	  MOV	R1,AD6
	  MOV	R0,#ADA
	  CLR	00H
 MULNML:  MOV	A,ADB
	  JZ	MULNMD
	  MOV	B,@R0
	  MUL	AB
	  ADD	A,@R1
	  MOV	@R1,A
	  JNB	00H,MULNM1
	  INC	B
 MULNM1:  MOV	A,B
	  DEC	R1
	  ADDC	A,@R1
	  MOV	@R1,A
	  MOV	00H,C
	  DEC	R0
	  DJNZ	R2,MULNML
 MULNMD:  MOV	R0,AD5
	  CLR	A
	  MOV	R2,AD2
 MULNMS:  XCH	A,@R0
	  INC	R0
	  DJNZ	R2,MULNMS
	  DJNZ	R3,MULNMB
	  RET

;  LLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLL
KKEYI:	  LCALL KKS1	   ; KEY SCANNING PROG
          JNZ   KLK1       ;  有键盘, 转跳 KLK1
  KN1:	  LCALL DELAY
          LCALL DELAY
          SJMP  KKEYI      ;  无键,转跳 KKEYI 继续测键

KLK1:	  LCALL DELAY
          LCALL DELAY
          LCALL KKS1
          JNZ   KLK2       ;  确实有键,转跳至 KLK2
          LCALL DELAY
          SJMP  KKEYI
                          ; --------------------------------------------
KLK2:	  MOV   P1,#0FEH		      ; THERE IS KEYI
          NOP
          JB    P1.4,NOK1
          MOV   A,#00H
          LJMP  GOHM
NOK1:     NOP
          JB    P1.5,NOK2
          MOV   A,#01H
          LJMP  GOHM
NOK2:     NOP
          JB    P1.6,NOK3
          MOV   A,#02H
          LJMP  GOHM
NOK3:     NOP
          JB    P1.7,NOK4
          MOV   A,#03H
          LJMP  GOHM
NOK4:     NOP
                         ; ---------------------------------------------

	  MOV   P1,#0FDH		      ; THERE IS KEYI
          NOP
          JB    P1.4,NOK5
          MOV   A,#04H
          LJMP  GOHM
NOK5:     NOP
          JB    P1.5,NOK6
          MOV   A,#05H
          LJMP  GOHM
NOK6:     NOP
          JB    P1.6,NOK7
          MOV   A,#06H
          LJMP  GOHM
NOK7:     NOP
          JB    P1.7,NOK8
          MOV   A,#07H
          LJMP  GOHM
NOK8:     NOP
                         ; ---------------------------------------------

          MOV   P1,#0FBH		      ; THERE IS KEYI
          NOP
          JB    P1.4,NOK9
          MOV   A,#08H
          LJMP  GOHM
NOK9:     NOP
          JB    P1.5,NOKA
          MOV   A,#09H
          LJMP  GOHM
NOKA:     NOP
          JB    P1.6,NOKB
          MOV   A,#0AH
          LJMP  GOHM
NOKB:     NOP
          JB    P1.7,NOKC
          MOV   A,#0BH
          LJMP  GOHM
NOKC:     NOP
                         ; ---------------------------------------------
          MOV   P1,#0F7H		      ; THERE IS KEYI
          NOP
          JB    P1.4,NOKD
          MOV   A,#0CH
          LJMP  GOHM
NOKD:     NOP
          JB    P1.5,NOKE
          MOV   A,#0DH
          LJMP  GOHM
NOKE:     NOP
          JB    P1.6,NOKF
          MOV   A,#0EH
          LJMP  GOHM
NOKF:     NOP
          JB    P1.7,NOKR
          MOV   A,#0FH
          LJMP  GOHM
NOKR:     RET
                         ; ---------------------------------------------

GOHM:     PUSH   ACC
KLK3:	  LCALL DELAY
          LCALL KKS1
          JNZ   KLK3
          LCALL DELAY
          LCALL KKS1
          JNZ   KLK3
          POP   ACC
          RET

 KKS1:    MOV   P1,#0F0H        ; IS THERE ANY
          NOP
          NOP
          NOP
          NOP
          NOP
          MOV   A,P1
          ORL   A,#0FH
          CPL   A
          RET       ;  IF THERE IS KEYING THEN A =/= 0； 如果A=0表示没有任何键
;LLLLLLLLLLLLLLLLLLLLLLLLLLLLLL

 ; TTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTT
 BCDHEX : NOP		       ; N BYTES COMPRESSED BCD CODES TO M BYTES HEX CODES
	  MOV	     30H,#07H  ; HERE N=M=7	   BCD(49,4A,4B,4C,4D,4E,4FH)--HEX(59,5A,5B,5C,5D,5E,5FH)
	  MOV	     31H,#07H  ; BCD码向16进制HEX码转换程序
	  MOV	     R1,#ADB
	  MOV	     R2,AD1
	  MOV	     R3,AD0
	  MOV	     A,#ADA
	  CLR	     C
	  SUBB	      A,R3
	  INC	     A
	  MOV	     R0,A
  DBNZ:   MOV	     @R1,#00H
	  DEC	     R1
	  DJNZ	      R2,DBNZ
	  SJMP	      DBNB
  DBNJ:   MOV	     R1,#ADB
	  MOV	     R2,AD1
	  CLR	     00H
	  CLR	     A
  DBNM:   XCH	     A,@R1
	  MOV	     B,#64H
	  MUL	     AB
	  MOV	     C,00H
	  ADDC	      A,@R1
	  MOV	     @R1,A
	  MOV	     00H,C
	  MOV	     A,B
	  DEC	     R1
	  DJNZ	      R2,DBNM
 DBNB:		CLR	   A
	  XCHD	      A,@R0
	  XCH	     A,@R0
	  SWAP	      A
	  MOV	     B,#0AH
	  MUL	     AB
	  ADD	     A,@R0
	  INC	     R0
 DBNA:		MOV	   R2,AD1
	  DEC	     R2
	  MOV	     R1,#ADB
	  ADD	     A,@R1
	  MOV	     @R1,A
 DBNL:		DEC	   R1
	  CLR	     A
	  ADDC	      A,@R1
	  MOV	     @R1,A
	  DJNZ	      R2,DBNL
	  DJNZ	      R3,DBNJ
	  RET
	  DB	      02H,12H

; llllllllllllllllllllllllllllllllllllllllllll
HEXBCD :  NOP			 ; 7 BYTE HEX TO 8 BYTE BCD : HEX(3XH-30H)-->BCD(4XH-40H)
  MUBTD:  MOV	     R0,#40H
	  MOV	     R7,#08H
	  CLR	     A
  LOPP1:  MOV	     @R0,A
	  INC	     R0
	  DJNZ	     R7,LOPP1

	  MOV	     R7,#38H
 LOOP4:   MOV	     R1,#30H
	  MOV	     R6,#07H
	  CLR	     C

  LOPP2:  MOV	     A,@R1
	  RLC	     A
	  MOV	     @R1,A
	  INC	     R1
	  DJNZ	     R6,LOPP2

	  MOV	     R5,#08H
	  MOV	     R0,#40H

  LOOP3:  MOV	     A,@R0
	  ADDC	     A,@R0
	  DA	     A
	  MOV	     @R0,A
	  INC	     R0
	  DJNZ	     R5,LOOP3
	  DJNZ	     R7,LOOP4
	  RET

      ;
;llllllllllllllllllllllllllllllllllllll

DSP1:	MOV     R1,40H
	INC     R1
        MOV     40H,R1
        MOV     A,@R1 ; DAT1
	MOV	P1,A
	SETB	RS
	CLR	RW
        nop
	CLR	E
        NOP
        NOP
	SETB	E
        LCALL   DDT9
        DJNZ	R2,DSP1
	RET

ENABLE:	CLR	RS
	CLR	RW
	MOV	P1,DAT
	CLR	E
        nop
	SETB	E
        LCALL   DDT9
	RET


ASC1:    MOV    DPTR,#TAJ
          MOVC   A,@A+DPTR
          RET
 TAJ:     DB     30H,31H,32H,33H,34H,35H,36H,37H,38H,39H,41H,42H,43H,44H,45H,46H
; KKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKK
 ASC:     MOV    DPTR,#TA6
          MOVC   A,@A+DPTR
          RET
 TA6:     DB     30H,31H,32H,33H,34H,35H,36H,37H,38H,39H,20H,48H,7AH,4DH
          DB     0E4H,73H,2EH  ;   0EH- u  ; 0FH- s  ;10H ->.


DISP3:	MOV	DAT,#38H ;8bit 2 Rol 5*7
	LCALL	ENABLE
	MOV	DAT,#0FH	;OPEN LCD : 00001DCB
	LCALL	ENABLE
	MOV	DAT,#06H	;LEFT TO RIGHT:
	LCALL	 ENABLE
	RET

       ;
;
   FB1:   MOV    R4,#14H
          MOV    R6,#00H
    RC5:  MOV    A,R6
          INC    R6
          MOVC   A,@A+DPTR
          MOV    B,R5
          INC    R5
          LCALL  DISP2
          DJNZ   R4,RC5
          RET

TC1:      DB     20H,20H,53H,49H,47H,4EH,41H,4CH,20H,54H,65H,73H,74H,73H,20H,20H
          ;                  SIGNAL_TESTS

;LLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLL
   FB6:   MOV    R4,#0AH  ; SQUARE: ,SAWTOOTH , TRIANGLE, LADDER
          MOV    R6,#00H
   RCV:   MOV    A,R6
          INC    R6
          MOVC   A,@A+DPTR
          MOV    B,R5
          INC    R5
          LCALL  DISP2
          DJNZ   R4,RCV
          RET

  KONX:    DB     20H,20H,20H,20H,4BH,4FH,4EH,58H,49H,4EH ; KONXIN

;LLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLL
 FCN9:   MOV    R4,#05H ;
          MOV    R6,#00H
   RCT9:  MOV    A,R6
          INC    R6
          MOVC   A,@A+DPTR
          MOV    B,R5
          INC    R5
          LCALL  DISP2
          DJNZ   R4,RCT9
          RET
  ;
  FN_A :  DB     46H,52H,45H,51H,3AH   ; FREQ:
  FN_B :  DB     50H,57H,20H,20H,3AH   ; PW  :
  FN_C :  DB     44H,55H,54H,59H,3AH   ; DUTY:

  ;LLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLL
    ;
WW45:    MOV    A,20H
          SJMP   OOLK
 DISP2:   MOV    20H,A
          CJNE   A,#3AH,NNO3A
          SJMP   OOLK
 NNO3A:   ANL    A,#0F0H
          CJNE   A,#30H,WW45
          MOV    A,20H
          ANL    A,#0FH
 OOLK:    MOV    R0,B
          MOV    @R0,A

          MOV    DAT,B  ; B是地址；A是显示数据
          MOV    A,20H
          LCALL	 ENABLE
	  MOV	 P1,A
          SETB	 RS
	  CLR	 RW
          nop
	  CLR	 E
          nop
	  SETB   E
          LCALL  DDT9
          RET

DISPV:    MOV    DAT,B  ; B是地址；A是显示数据
          LCALL	 ENABLE
	  MOV	 P1,A
          SETB	 RS
	  CLR	 RW
          nop
	  CLR	 E
          nop
	  SETB   E
          LCALL  DDT9
          RET
       ;
;JJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJ
DELAY:   MOV   R1,#0FH  ;    9H
  WWW:   MOV   R0,#0FFH
  NMN:   DJNZ  R0,NMN
         DJNZ  R1,WWW
	 RET

  WWA:   MOV   R0,#0F0H
  NMA:   DJNZ  R0,NMA
         DJNZ  R1,WWA
	 RET


DDT9:   MOV   R3,#1FH
DDT8:   MOV   R2,#0FFH
DDT7:   DJNZ  R2,DDT7
        DJNZ  R3,DDT8
        RET

H4F20:  MOV    4FH,20H
        MOV    4EH,21H
        MOV    4DH,22H
        MOV    4CH,23H
        MOV    4BH,24H
        MOV    4AH,#00H
        MOV    49H,#00H
        RET

H5AT4A: MOV    4AH,5AH
        MOV    4BH,5BH
        MOV    4CH,5CH
        MOV    4DH,5DH
        MOV    4EH,5EH
        MOV    4FH,5FH
        RET

  ; hhhhhhhhhhhhJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJ
 ; PPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPP


  H5A27:  MOV    5AH,#00H
          MOV    5BH,#00H
          MOV    5CH,27H
          MOV    5DH,26H
          MOV    5EH,25H
          MOV    5FH,24H
          RET

  H5A23:  MOV    5AH,#00H
          MOV    5BH,#00H
          MOV    5CH,23H
          MOV    5DH,22H
          MOV    5EH,21H
          MOV    5FH,20H
          RET
; JJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJ



  NL0:    MOV    R2,#05H
  NL1:    CLR    A
          MOV    @R1,A
          INC    R1
          DJNZ   R2,NL1
          RET

 ;LLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLL
  SEND8:  MOV    R2,#0CH
  SEND7:  MOV    R0,#44H
          MOV    R1,#54H
  RRQ9:   MOV    A,@R1
          INC    R1
          MOV    @R0,A
          INC    R0
          DJNZ   R2,RRQ9
          RET

  RRQ10:  MOV    R2,#07H
   WWE4:  MOV    A,@R1
          DEC    R1
          MOV    @R0,A
          INC    R0
          DJNZ   R2,WWE4
          RET


  DDD:    MOV   30H,#07H
  GNN:    LCALL DDX
          DJNZ  30H,GNN
          RET


  DDX:    MOV   21,#0FFH
  WWWA:   MOV   20,#0FFH
  NMNA:   DJNZ  20,NMNA
          DJNZ  21,WWWA
          RET
   ;---------------------------------------------------------------
   DPTR1: CLR   C
          MOV   A,DPL
          SUBB  A,#01H
          MOV   DPL,A
          MOV   A,DPH
          SUBB  A,#00H
          MOV   DPH,A
          RET

  ; KKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKK 测频率 LLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLL
 ;HHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHH
 ;KKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKK
                                                               ; 测频率
;   F = {(TCLK X 50MHz ) X 1000000} / BCLK
 TESTF:   SETB   P0.7        ; START 口预备
          CLR    P0.1        ; CL
          SETB   P0.7        ; EEND：
          SETB   P0.2        ; SPUL：选择CL为预置门控信号
          CLR    P0.0
          SETB   P0.0
          CLR    P0.0        ; 清零
          SETB   P0.1        ; CL  : 预置门打开
 WWTT:    JNB    P0.7,WWTT   ;  测START口，为1，表明已经开始计数，否则继续等待

          MOV    R1,#9FH
          MOV    A,09H
          JZ     FIRS1
          LCALL  WWA ;          ; DELAY1      ;  已经开始计数，设置计数时间
          SJMP   FIRS2

 FIRS1:   LCALL  WWW
 FIRS2:   CLR    P0.1        ;  设置CL为0，关闭预置门

 WWTT1:   JB     P0.7,WWTT1  ;  测START口，若为1，表明仍在计数，继续等待
          SETB   P0.1        ;  计数结束，可以读出计数结果
          SETB   P0.1

          CLR    P0.6        ; SEL0 ： 读标准频率数
          CLR    P0.5        ; SEL1
          CLR    P0.4        ; SEL2
          MOV    P2,#0FFH
          NOP
          NOP
          NOP
          MOV    A,P2
          MOV    20H,A       ; 读标准频率最底8位数

          SETB   P0.4   ; SEL0
          CLR    P0.5   ; SEL1
          MOV    A,P2
          MOV    21H,A

          CLR    P0.4   ; SEL0
          SETB   P0.5   ; SEL1
          MOV    A,P2
          MOV    22H,A

          SETB   P0.4   ; SEL0    23H,22H,21H,20H  标准频率计数
          SETB   P0.5   ; SEL1
          MOV    A,P2
          MOV    23H,A       ; 读标准频率最高8位数
          ; IIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIII
          CLR    P0.4   ; SEL0
          CLR    P0.5   ; SEL1

          SETB   P0.6   ; SEL2  读待测频率数

          MOV    A,P2
          MOV    24H,A

          SETB   P0.4   ; SEL0
          CLR    P0.5   ; SEL1
          MOV    A,P2
          MOV    25H,A

          CLR    P0.4   ; SEL0
          SETB   P0.5   ; SEL1
          MOV    A,P2
          MOV    26H,A

          SETB   P0.4   ; SEL0    27H,26H,25H,24H  待测频率计数
          SETB   P0.5   ; SEL1
          MOV    A,P2
          MOV    27H,A
          CLR    P0.1
    ; KKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKK计算

          MOV    4AH,#24H ;16H      ;  50MHZ X 1000000  = 2D79883D2000H
          MOV    4BH,#61H ;0BCH     ;  40MHZ X 1000000  = 246139CA8000H
          MOV    4CH,#39H ;0C4H     ;  250MHZ X 1000000 = E3 5F A9 31 A0 00H
          MOV    4DH,#0CAH ;23H
          MOV    4EH,#80H ;90H
          MOV    4FH,#00H   ;#00H

   SEC2:  LCALL  H5A27
          LCALL  MULNM                ;   50MHZ X 1000000 = 2D79883D2000H
          LCALL  SEND8
          LCALL  H5A23
          LCALL  DIVD1

          MOV    R0,#30H
          MOV    R1,#4FH
          LCALL  RRQ10
          MOV    36H,#00H
          LCALL  HEXBCD

          MOV    16H,#0FH
          MOV    A,47H
          ANL    A,#0FH
          JNZ    JB47
          MOV    A,46H
          ANL    A,#0F0H
          JNZ    H46N
          MOV    A,46H
          ANL    A,#0FH
          JNZ    L46N    ;
          MOV    A,45H
          ANL    A,#0F0H
          JNZ    H45N
          MOV    A,45H
          ANL    A,#0FH
          JNZ    L45N
          MOV    A,44H
          ANL    A,#0F0H
          JNZ    H44N
          MOV    A,44H
          ANL    A,#0FH
          JNZ    L44N
          MOV    A,43H
          ANL    A,#0F0H
          JNZ    H43N
          MOV    A,43H
          ANL    A,#0FH
          JNZ    L43N
          SJMP   L43Y
  JB47:   SJMP   JM47

  L43Y:   MOV    R0,#40H     ; 0.5HZ
          LCALL  DIS_A
          MOV    16H,#00H
          MOV    0AH,#40H
          RET

  L43N:   MOV    R0,#40H     ; 1HZ,4HZ
          LCALL  DIS_A
          MOV    0AH,#40H
          RET

   H43N:  MOV    R0,#40H     ; 16H
          LCALL  DIS_B
          MOV    0AH,#20H
          RET

  L44N:   MOV    R0,#41H
          LCALL  DIS_A
          MOV    0AH,#10H
          RET

  H44N:   MOV    R0,#41H
          LCALL  DIS_B
          MOV    0AH,#08H
          RET

  L45N:   MOV    R0,#42H
          LCALL  DIS_A
          MOV    0AH,#04H
          RET

  H45N:   MOV    R0,#42H
          LCALL  DIS_B
          MOV    0AH,#02H
          RET

  L46N:   MOV    R0,#43H
          LCALL  DIS_A
          MOV    0AH,#01H
          RET

  H46N:   MOV    R0,#43H
          LCALL  DIS_B
          MOV    0AH,#60H
          RET

JM47:     MOV    R0,#44H
          LCALL  DIS_A
          MOV    0AH,#70H
          RET


 ; YYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYY;   测脉宽  LLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLL
; OOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOO  测脉宽  KKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKK
WITH:
          SETB   P0.3        ; EEND 口预备
          CLR    P0.2        ; SPUL：选择测脉宽，CL设为测脉宽控制信号
          SETB   P0.1        ; CL  : 设CL为1，则测高电平脉宽
          NOP
          CLR    P0.0
          SETB   P0.0
          CLR    P0.0        ; 清零，同时启动脉宽计数
          NOP
          NOP
          NOP
 WWTT2:   JNB    P0.3,WWTT2  ;  测EEND口，为1，表明脉宽计数结束
          NOP
          SETB   P0.1
          SETB   P0.1
          CLR    P0.6        ; SEL0 ： 读标准频率数
          CLR    P0.5        ; SEL1
          CLR    P0.4        ; SEL2
          MOV    P2,#0FFH
          NOP
          NOP
          NOP
          MOV    A,P2
          MOV    20H,A       ; 读标准频率最底8位数
          SETB   P0.4   ; SEL0
          CLR    P0.5   ; SEL1
          MOV    A,P2
          MOV    21H,A
          CLR    P0.4   ; SEL0
          SETB   P0.5   ; SEL1
          MOV    A,P2
          MOV    22H,A
          SETB   P0.4   ; SEL0    23H,22H,21H,20H  标准频率计数
          SETB   P0.5   ; SEL1
          MOV    A,P2
          MOV    23H,A       ; 读标准频率最高8位数
          ; LLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLL
          MOV    R1,#4AH
          LCALL  NL0

          MOV    4FH,#7DH    ;    X 40MHZ周期为25nS，X 5 =125 =7DH
  THD2:   LCALL  H5A23       ;    X 250MHZ=     4ns, X 5 = 20 =14H
          LCALL  MULNM
          LCALL  SEND8

          MOV    R1,#5AH
          LCALL  NL0
          MOV    5FH,#32H
          LCALL  DIVD1

          MOV    R0,#30H
          MOV    R1,#4FH
          LCALL  RRQ10
          MOV    36H,#00H
          LCALL  HEXBCD

          MOV    A,44H
          ANL    A,#0FH
          JNZ    LL44   ;   CJNE   A,#00H,LL44
          MOV    A,43H
          ANL    A,#0F0H
          JNZ    HH43       ;  CJNE   A,#00H,HH43
          SJMP   LL43Y
LL44:     SJMP   LL44N
HH43:     SJMP   HH43N


; PPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPP
LL43Y:    MOV    R0,#40H
          LCALL  DIS_A
          MOV    0AH,#04H
          RET
; PPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPP
HH43N:    MOV    R0,#40H
          LCALL  DIS_B
          MOV    0AH,#02H
          RET
; PPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPP
LL44N:    MOV    R0,#41H
          LCALL  DIS_A
          MOV    0AH,#01H
          RET
; LLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLL 测占空比 LLLLLLLLLLLLLLLLLLLLLLLLLLLLL

; 测占空比
RATO:
          SETB   P0.3        ; EEND 口预备
          CLR    P0.2        ; SPUL：选择测脉宽，CL设为测脉宽控制信号
          SETB   P0.1        ; CL  : 设CL为1，则测高电平脉宽
          NOP
          CLR    P0.0
          SETB   P0.0
          CLR    P0.0        ; 清零，同时启动脉宽计数
          NOP
          NOP
          NOP
 WWTT5:   JNB    P0.3,WWTT5  ;  测EEND口，为1，表明脉宽计数结束
          NOP
          SETB   P0.1
          SETB   P0.1
          CLR    P0.6        ; SEL0 ： 读标准频率数

          CLR    P0.5        ; SEL1
          CLR    P0.4        ; SEL2
          MOV    P2,#0FFH
          NOP
          NOP
          NOP
          MOV    A,P2
          MOV    20H,A       ; 读标准频率最底8位数
          SETB   P0.4   ; SEL0
          CLR    P0.5   ; SEL1
          MOV    A,P2
          MOV    21H,A
          CLR    P0.4   ; SEL0
          SETB   P0.5   ; SEL1
          MOV    A,P2
          MOV    22H,A
          SETB   P0.4   ; SEL0    23H,22H,21H,20H  标准频率计数
          SETB   P0.5   ; SEL1
          MOV    A,P2
          MOV    23H,A       ; 读标准频率最高8位数
          ; HHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHH
          SETB   P0.3        ; EEND 口预备
          CLR    P0.2        ; SPUL：选择测脉宽，CL设为测脉宽控制信号
          CLR    P0.1        ; CL  : 设CL为1，则测低高电平脉宽
          NOP
          CLR    P0.0
          SETB   P0.0
          CLR    P0.0        ; 清零，同时启动脉宽计数
          NOP
          NOP
          NOP
 WWTT4:   JNB    P0.3,WWTT4  ;  测EEND口，为1，表明脉宽计数结束
          NOP
          SETB   P0.1
          SETB   P0.1
          CLR    P0.6        ; SEL0 ： 读标准频率数

          CLR    P0.5        ; SEL1
          CLR    P0.4        ; SEL2
          MOV    A,P2
          MOV    24H,A       ; 读标准频率最底8位数
          SETB   P0.4   ; SEL0
          CLR    P0.5   ; SEL1
          MOV    A,P2
          MOV    25H,A
          CLR    P0.4   ; SEL0
          SETB   P0.5   ; SEL1
          MOV    A,P2
          MOV    26H,A
          SETB   P0.4   ; SEL0    27H,26H,25H,24H  标准频率计数
          SETB   P0.5   ; SEL1
          MOV    A,P2
          MOV    27H,A       ; 读标准频率最高8位数
          ; LLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLL
          ; 高电平脉宽加低电平脉宽   27H/26H/25H/24H + 23H/22H/21H/20H = 27H/26H/25H/24H
          CLR    C
          MOV    A,24H
          ADDC   A,20H
          MOV    24H,A
          MOV    A,25H
          ADDC   A,21H
          MOV    25H,A
          MOV    A,26H
          ADDC   A,22H
          MOV    26H,A
          MOV    A,27H
          ADDC   A,23H
          MOV    27H,A

          MOV    R1,#4AH
          LCALL  NL0
          MOV    4EH,#03H
          MOV    4FH,#0E8H   ;    X 1000  =  3E8H
          LCALL  H5A23
          LCALL  MULNM
          LCALL  SEND8
          LCALL  H5A27
          LCALL  DIVD1

          MOV    R0,#30H
          MOV    R1,#4FH
          LCALL  RRQ10
          MOV    36H,#00H
          LCALL  HEXBCD
          MOV    R0,#40H
          LCALL  DIS_A
          MOV    0AH,#02H
          RET
  ; JJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJ
TESTFF:
          MOV   1BH,#0C5H
          MOV   1CH,#17H
          MOV   0DH,#0CH ; z
          MOV   0EH,#0BH ; H
          MOV   0FH,#0AH ;
          MOV   0CH,#0AH
          MOV   A,0AH
          CJNE  A,#01H,POIN1
 BASE:    MOV    B,#0CDH
          SJMP   POI8 ;          LCALL  DISP2
 POIN1:   CJNE  A,#02H,POIN2
          MOV    B,#0CCH
          SJMP   POI8 ;
 POIN2:   CJNE  A,#04H,POIN3
          MOV    B,#0CBH
          SJMP   POI8 ;
 POIN3:   CJNE  A,#08H,POIN4
          MOV    B,#0CAH
          SJMP   POI8 ;
 POIN4:   CJNE  A,#10H,POIN5
          MOV    B,#0C9H
          SJMP   POI8 ;
 POIN5:   CJNE  A,#20H,POIN6
          MOV    B,#0C8H
          SJMP   POI8 ;
 POIN6:   CJNE  A,#40H,POIN7
          MOV    B,#0C7H
          SJMP   POI8 ;
 POIN7:   CJNE  A,#60H,POIN8
          MOV   B,#0C8H
          SJMP   POI8 ;
 POIN8:   CJNE  A,#70H,POIN9
          MOV    B,#0C9H
          SJMP   POI8 ;
POIN9:    RET

POI8:     MOV   A,#2EH
          MOV   1AH,B
          LCALL DISP2
          MOV   R7,#0BH
 RRD1:    MOV   A,1BH  ; 1BH中装地址
          INC   A
          CJNE  A,1AH,NOEQ
          INC   A
 NOEQ:    MOV   1BH,A
          MOV   R1,1CH  ; 1CH装数据
          DEC   R1
          MOV   1CH,R1
          MOV   A,R1
          CJNE  A,#0FH,NOTX6
          MOV   A,0AH
          ANL   A,#60H
          CJNE  A,#60H,NOTX6
          MOV   0FH,#0DH
 NOTX6:   MOV   A,@R1
          LCALL ASC
          MOV   B,1BH
          LCALL DISP2
          DJNZ  R7,RRD1
          RET


         ; KKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKK

TESTPW:   MOV   1BH,#0C5H
          MOV   1CH,#17H
          MOV   0DH,#0FH ; z
          MOV   0EH,#0EH ; H
          MOV   0FH,#0AH ;
          MOV   0CH,#0AH
          MOV   A,0AH
          CJNE  A,#01H,POI1
 BASE1:   MOV   B,#0CDH
          SJMP  POI8 ;          LCALL  DISP2
 POI1:    CJNE  A,#02H,POI2
          MOV   B,#0CCH
          SJMP  POI8 ;
 POI2:    CJNE  A,#04H,POI3
          MOV   B,#0CBH

 POI3:    MOV    A,#2EH  ; 小数点
          MOV    1AH,B
          LCALL  DISP2
          MOV    R7,#0AH
 RRD2:    MOV    A,1BH  ; 1BH中装地址
          INC    A
          CJNE   A,1AH,NOE2
          INC    A
 NOE2:    MOV    1BH,A
          MOV    R1,1CH  ; 1CH装数据
          DEC    R1
          MOV    1CH,R1
          MOV    A,@R1
          LCALL  ASC
          MOV    B,1BH
          LCALL  DISP2
          DJNZ   R7,RRD2
          RET
; JJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJ
TESTD:    MOV    A,12H
          LCALL  ASC
          MOV    B,#0CAH
          LCALL  DISP2
          MOV    A,11H
          LCALL  ASC
          MOV    B,#0CBH
          LCALL  DISP2
          MOV    A,#2EH
          MOV    B,#0CCH
          LCALL  DISP2
          MOV    A,10H
          LCALL  ASC
          MOV    B,#0CDH
          LCALL  DISP2
          MOV    A,#25H
          MOV    B,#0CFH
          LCALL  DISP2
          RET
; KKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKK

DIS_A:    MOV    A,@R0     ; 40H     ; 显示
          ANL    A,#0FH
          MOV    10H,A
          MOV    A,@R0
          ANL    A,#0F0H
          SWAP   A
          MOV    11H,A
          INC    R0

          MOV    A,@R0
          ANL    A,#0FH
          MOV    12H,A
          MOV    A,@R0
          ANL    A,#0F0H
          SWAP   A
          MOV    13H,A
          INC    R0

          MOV    A,@R0
          ANL    A,#0FH
          MOV    14H,A
          MOV    A,@R0
          ANL    A,#0F0H
          SWAP   A
          MOV    15H,A
          INC    R0

          MOV    A,@R0
          ANL    A,#0FH
          MOV    16H,A
          RET

  DIS_B:  MOV    A,@R0  ;  43H
          ANL    A,#0F0H
          SWAP   A
          MOV    10H,A

          INC    R0
          MOV    A,@R0    ; 44H                             ; 显示
          ANL    A,#0FH
          MOV    11H,A
          MOV    A,@R0
          ANL    A,#0F0H
          SWAP   A
          MOV    12H,A

          INC    R0
          MOV    A,@R0     ;    45H
          ANL    A,#0FH
          MOV    13H,A
          MOV    A,@R0
          ANL    A,#0F0H
          SWAP   A
          MOV    14H,A

          INC    R0
          MOV    A,@R0  ;  46H
          ANL    A,#0FH
          MOV    15H,A
          MOV    A,@R0
          ANL    A,#0F0H
          SWAP   A
          MOV    16H,A
          RET

 ; -----------------------------------功能1：测频率、测占空比、测脉宽-----------------------------(1)
 ;KKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKK



     ;------------------------------------------------------开始--------------------------------------------------------------------
 CLR88:   SETB   P3.7
          CLR    P3.0

          CLR    P0.4    ;  P2.4    ;  LOCK1->
          CLR    P0.5    ;  P2.5    ;  LOCK2
          CLR    P3.1
          SETB   P3.1
          CLR    P3.1

          MOV    2AH,#00H
          CLR    A
          MOV    2BH,#31H
          MOV    2DH,A    ; 用户自定制系统标志字

             ; JJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJ
          MOV	DAT,#01H      ; CLEAR
	  LCALL	ENABLE

          CLR    P3.5
          CLR    P0.0
          MOV    79H,#00H
          RET
;LLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLL
;LLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLL
;LLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLL
XPOS   EQU   40H                       	;定义列地址
YPOS   EQU   41H                        ;定义行地址
FIRST_COL    EQU	30H		;定义字符/汉字显示起始行
FIRST_ROW    EQU	31H		;定义字符/汉字显示起始列
HZK_WID	     EQU	32H		;定义字符/汉字显示长度
HZK_LIN	     EQU	33H		;定义字符/汉字显示行数
FIRST_ADD	EQU	34H 		;定义字符/汉字显示起始位置
START_ADD	EQU	35H       	;起始位置缓存单元
FIRST_LIN	EQU	36H		;起始行位置缓存单元
G_COLUMN	EQU	37H		;定义图形显示起始行
G_ROW		EQU	38H		;定义图形显示起始列
G_WID		EQU	39H		;定义图形显示宽度
;------------------------------------------------------------------------------------------------------
CCC:
	CLR	RW
LCD:
        LCALL   LCDRESET		;调用系统初始化程序
        CALL    HZKLIB                  ;汉字显示
        CALL    DL8X4                   ;延时
;-------------------------
        CALL    HZK_2                 ;KONXIN公司广告
        CALL    HZK_3
        CALL    HZK_4
        SJMP    CCC

        CALL    HZK_5
        CALL    DDD
        CALL    CLEAR                   ;清屏
        RET
DISP_A:
	MOV   FIRST_ADD,#00H  		;设定字符/汉字显示起始位置为第一个显示单元
        MOV   FIRST_LIN,#01H		;设定字符/汉字显示起始位置为第一行
        MOV   HZK_WID,#08H		;每行显示汉字个数
        MOV   HZK_LIN,#04H		;显示行数
        MOV   START_ADD,#00H       	;清首个显示地址缓存单元
        LCALL	HZK_DISP             	;调用汉字显示子程序
        RET



HZKLIB:  ;显示汉字子程序
        MOV   DPTR, #TAB 		;需要显示汉字机内码数据表
HZ8X4:	MOV   FIRST_ADD,#00H  		;设定字符/汉字显示起始位置为第一个显示单元
        MOV   FIRST_LIN,#01H		;设定字符/汉字显示起始位置为第一行
        MOV   HZK_WID,#08H		;每行显示汉字个数
        MOV   HZK_LIN,#04H		;显示行数
        MOV   START_ADD,#00H       	;清首个显示地址缓存单元
        LCALL	HZK_DISP             	;调用汉字显示子程序
        RET
DL8X4:  CALL    DDD                   ;延时
        MOV     A,#01H                  ;指令#01H为：清除屏幕文字，把地址指针指向00H单元
        CALL    LCDWC
        RET

HZK_2:  ;显示汉字子程序
     	MOV   FIRST_ADD,#00H  		;设定字符/汉字显示起始位置为第一个显示单元
        MOV   FIRST_LIN,#02H		;设定字符/汉字显示起始位置为第一行
        MOV   DPTR, #TAB_2 		;需要显示汉字机内码数据表
        MOV   HZK_WID,#08H		;每行显示汉字个数
        MOV   HZK_LIN,#02H		;显示行数
        MOV   START_ADD,#00H       	;清首个显示地址缓存单元
        LCALL	HZK_DISP             	;调用汉字显示子程序
        LCALL   DL8X4
        RET
HZK_3:  MOV   DPTR, #TAB_3
        CALL  HZ8X4
        SJMP  DL8X4
HZK_4:  MOV   DPTR, #TAB_4
        CALL  HZ8X4
        SJMP  DL8X4
HZK_5:  MOV   DPTR, #TAB_5
        CALL  HZ8X4
        SJMP  DL8X4


CLEAR:    ;清除图形显示CGRAM
       MOV   A,#00
       CALL  LCDFILL
       RET

LCDFILL:
       MOV    R4,A
       MOV    XPOS,#0
       MOV    YPOS,#0
LCD_A1:MOV    YPOS,#0
LCD_A2:
       MOV    A,#36H                   ;选择扩充指令集关闭图形显示
       CALL   LCDWC
       ;CALL   LCDPOS
       MOV    A,XPOS
       ADD    A,#80H
       CALL   LCDWC
       MOV    A,YPOS
       ADD    A,#80H
       CALL   LCDWC
       MOV    B,A
       MOV    A,#30H                   ;重新选择基本指令集
       CALL   LCDWC
       MOV    A,R4
       CALL   LCDWD
       CALL   LCDWD
       INC    YPOS
       MOV    A,B
       CJNE   A,#87H,LCD_A2             ;最后一列地址?87H
       INC    XPOS
       MOV    A,XPOS
       CJNE   A,#20H,LCD_A1             ;最后行地址为80H+20H=0A0H
       MOV    XPOS,#0
LCD_A3:MOV    YPOS,#0
LCD_A4:
       MOV    A,#36H
       CALL   LCDWC
       MOV    A,XPOS
       ADD    A,#80H
       CALL   LCDWC
       MOV    A,YPOS
       ADD    A,#88H
       CALL   LCDWC
       MOV    B,A
       MOV    A,#30H                    ;重新选择基本指令集
       CALL   LCDWC
       MOV    A,R4
       CALL   LCDWD
       CALL   LCDWD
       INC    YPOS
       MOV    A,B
       CJNE   A,#8FH,LCD_A4              ;最后一列地址为8FH
       INC    XPOS
       MOV    A,XPOS
       CJNE   A,#20H,LCD_A3              ;最后行地址为80H+20H=0A0H
       RET

CHR_DISP:  ;字符显示子程序
          MOV  R0,#50H
	  MOV R1,HZK_WID
CHR10:	  LCALL	  LCDPOS		 ;调用调整地址单元子程序
          MOV   A,#89H
;	  MOV A, START_ADD		 ;设定DDRAM地址，显示位置地址
          LCALL LCDWC
CHR11:    MOV  A,@R0			 ;读取显示字符
          LCALL LCDWD			 ;显示单个字符
          INC R0
          DJNZ	R1,CHR11
          RET
;=========
;例：在第1行、第2列 显示10个数字
CHR_01:
          ACALL  TTT_1
          MOV    FIRST_LIN,#1
          MOV    FIRST_ADD,#0
          MOV    HZK_WID,#10
          LCALL  CHR_DISP
          RET
TTT_1:
          MOV    A,#30H
          MOV    R1,#50H
          MOV    R2,#10H
TTT_L1:   MOV    @R1,A
          INC    R1
          INC    A
          DJNZ   R2,TTT_L1
          RET

HZK_DISP:   ;汉字显示子程序
	  MOV R1,HZK_WID
HZK10:	  LCALL	  LCDPOS		 ;调用调整地址单元子程序
	  MOV A, START_ADD		 ;设定DDRAM地址，显示位置地址
          LCALL LCDWC
HZK11:   CLR A				 ;因为要连续输入机内码高位（区码）、低位（位码）
          MOVC A, @A+DPTR		 ;所以要输入两次数据，如果是字符就是输入两个字符字符代码可以看说明书
          LCALL LCDWD			 ;DATA	LCDWC
          INC DPTR			 ;显示地址会自动加一，如果连续写就不用再输入地址，空白可用某空白汉字或字符代替
          CLR A
          MOVC A, @A+DPTR
          LCALL LCDWD
          LCALL DELAY03
          INC DPTR
          DJNZ	R1,HZK11
          MOV	R1,HZK_WID		;调整显示长度
          INC	FIRST_LIN          	;跳到下一行
          DJNZ	HZK_LIN,HZK10
          RET
LCDRESET:
        LCALL DDD              	;延时

					;首先选择基本指令集
        MOV A, #30H			;30---基本指令操作
        LCALL  LCDWC
        MOV    A,#30H                   ;使用8位控制界面
	LCALL  LCDWC
        MOV A, #01H			;指令#01H为：清除屏幕文字，把地址指针指向00H单元
        LCALL  LCDWC			;
        LCALL  DDD
        LCALL  DDD
        MOV A, #06H			;指定在资料写入或读取时，设定游标的移动方向及指定显示的移位
        LCALL  LCDWC
        MOV    A,#0CH
        CALL   LCDWC
        LCALL  DDD
        RET
;---------------------------------------------------------
;SEARCH ADDRESS                                          -
;目的是为了转换地址单元为DDRAM地址单元，以方便           -
;定义显示位置                                            -
;汉字显示DDRAM位置为：第一行：80H----87H                 -
;                     第二行：90H----97H                 -
;		      第三行：88H----8FH                 -
;		      第四行：98H----9FH                 -
;---------------------------------------------------------
LCDPOS: PUSH	DPH			;地址转换子程序
	PUSH   	DPL
	PUSH	A
	MOV	DPTR,#LINE_ADD		;LINE-ADD为地址表指针
	MOV	A,FIRST_LIN
	MOVC	A,@A+DPTR
	ADD	A,FIRST_ADD
	MOV	START_ADD,A
	POP	A
	POP	DPL
	POP	DPH
	RET
LINE_ADD:
	DB  	00H,80H,90H,88H,98H,00H
;READ:   MOV     P3, #0FBH       	;读数据子程序
					;P3--CONTRAL	I/O
        NOP				;P3=11111011B   RS=1	R/W=1   READ DATA
        SETB E				;E=E(I/O)
        LCALL  DDD
        MOV A, P1			;P1=DATA(I/O)
        NOP
        CLR E
        RET



CHK_BUSY:
         LCALL  DDT9
         RET

PUSH    ACC
         CLR     RS			;读忙状态子程序
         SETB    RW
         SETB    E
CHK_B:   NOP
         JB   P0.7,CHK_B
         CLR  E
         POP  ACC
         RET


LCDWD:   ;写数据子程序
        LCALL	CHK_BUSY		;P3--CONTRAL	I/O
        NOP				;RS=1	RW=0  WRITE DATA
        SETB	RS
        CLR	RW
        SETB    E                       ;E=1
        MOV     P1, A			;P1=DATA(I/O)
        NOP
        CLR     E
        NOP
        MOV     P1,#0FFH
        LCALL   DDD
        RET



LCDWC:    ;写指令子程序
        LCALL	CHK_BUSY		;以确保上一指令/数据模块已经接收处理完
        NOP				;RS=0	WRITE	INSTRUTION
        CLR 	RS                      ;RW=0
        CLR	RW
        SETB E				;E=1
        MOV P1, A			;P1=DATA(I/O)
        NOP
        CLR E
        NOP
        MOV     P1,#0FFH
        LCALL   DDD
        RET

DELAY01: MOV  R6, #50
DE_A:   MOV  R7, #0
DE_B:   DJNZ R7, DE_B
        DJNZ R6, DE_A
        RET

DELAY02: MOV  R6, #6
DE_A1:   MOV  R7, #18h
DE_B1:   DJNZ R7, DE_B1
         DJNZ R6, DE_A1
         RET
DELAY03: MOV  R5,#02H
DE_6:	 MOV  R6,#0BFH
DE_4:    MOV  R7,#0BFH
DE_5:    DJNZ R7,DE_5
         DJNZ R6,DE_4
         NOP
         NOP
         DJNZ R5,DE_6
         RET

TAB:    DB  "杭州康芯电子公司"
        DB  "  热情为您服务  "
        DB  "www.kx-soc.com  "
        DB  "TEL0571-88914587"
TAB_2:  DB  "曾经沧海难为水  "
        DB  "  除却巫山不是云"
TAB_3:  DB  "GW-48EDA实验系统"
        DB  "  SOPC实验系统  "
        DB  "Nios实验开发系统"
        DB  "现代DSP 实验系统"

TAB_4:  DB  "现代计算机组成与"
        DB  "体系结构实验系统"
        DB  "嵌入式实验系统  "
        DB  "电子设计竞赛板  "

TAB_5:  DB  "高精度合成信号源"
        DB  "采用FPGA-DDS技术"
        DB  "具有ASK FSK PSK "
        DB  "AM/FM/PM调制输出"

          END

          END
;----------------------------------------------------------------------------------------

