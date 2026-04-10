
 ; 等精度频率/脉宽/占空比计单片机程序;2005-8-27

          ORG 0000H
          LJMP    MAIN
          ORG     0030H
MAIN :    MOV   SP,#60H

          LCALL  NL0            ;关闭数码显示
          MOV  10H,#01H
          MOV  11H,#02H
          MOV  12H,#03H
          MOV  13H,#04H
          MOV  14H,#05H
          MOV  15H,#06H
          MOV  16H,#07H
          MOV  17H,#0FH
          MOV  0AH,#55H
          LCALL DIRR0

          MOV	DAT,#01H	;CLEAR

          MOV   10H,#0AH
          MOV   3FH,#0FH
          MOV   3EH,#00H
          MOV   3DH,#00H
          MOV   3CH,#00H
          MOV   0AH,#00H
          MOV   0BH,#00H
          MOV   A,#0FH

KKE1:     LCALL KKEYI       ;键盘信号搜索
 KCACOM:  LCALL KCOM1    ;  A > 9 执行键盘命令
          LJMP  KKE1

 DELAY:   MOV   R1,#04H
  WWW:    MOV   R0,#0FFH
  NMN:    DJNZ  R0,NMN
          DJNZ  R1,WWW
	  RET

 DELAY1:  MOV   R1,#6FH
  WWW1:   MOV   R0,#0FFH
  NMN1:   DJNZ  R0,NMN1
          DJNZ  R1,WWW1
	  RET

DELAY2:   MOV   R1,#0fFH
  WWW2:   MOV   R0,#0FFH
  NMN2:   DJNZ  R0,NMN2
          DJNZ  R1,WWW2
	  RET
    ; 66666666666666666666666666666666666666666666666

  KN888:  LJMP   KN88
  KCOM1:  CJNE   A,#00H,KN888 ; 键1控制
          MOV    18H,#25H
          MOV    17H,#0EH
          MOV    0BH,#00H
          MOV    0AH,#00H
          LJMP   TESTF          ; 测频率

KNJ99:    LJMP   KN99
KN88:     CJNE  A,#01H,KNJ99 ; 键2控制
          MOV    17H,#0CH

          MOV    0BH,#00H
          MOV    0AH,#00H
          LJMP   RATO           ;  测占空比


KAAN7:    LJMP   KAAN   ;  测脉宽
KN99:     CJNE  A,#02H,KAAN7       ; 键3控制
          MOV   17H,#0AH
          MOV   18H,#27H
          MOV    0BH,#00H
          MOV    0AH,#00H
          LJMP   WITH

 ;PPPPPPPPPPPPPPPPPPPPPPPPPPPPP

 KAAN:    CJNE  A,#03H,KBBN     ;  测相差   ; 键4控制
          RET

 KBBN:    CJNE  A,#04H,KDDN        ; 键5控制

          RET

KDDN:     CJNE  A,#05H,KEEN        ; 键6控制

          RET

KEEN:     CJNE  A,#06H,KFFN         ; 键7控制

          RET

 KFFN:     CJNE  A,#07H,KZZN          ; 键8控制
          RET


KZZN:     RET
; LLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLL

; 测频率
;   F = {(TCLK X 50MHz ) X 1000000} / BCLK
 TESTF:   LCALL DIRR0
          LCALL  DELAY2
          SETB   P0.7        ; START 口预备
          CLR    P0.1        ; CL
          SETB   P0.3        ; EEND：
          SETB   P0.2        ; SPUL：选择CL为预置门控信号
          CLR    P0.0
          SETB   P0.0
          CLR    P0.0        ; 清零
          SETB   P0.1        ; CL  : 预置门打开
 WWTT:    JNB    P0.7,WWTT   ;  测START口，为1，表明已经开始计数，否则继续等待

          LCALL  DELAY1      ;  已经开始计数，设置计数时间
          CLR    P0.1        ;  设置CL为0，关闭预置门

 WWTT1:   JB     P0.7,WWTT1  ;  测START口，若为1，表明仍在计数，继续等待
          CLR    P0.1        ;  计数结束，可以读出计数结果

          CLR    P0.6        ; SEL0 ： 读标准频率数

          CLR    P0.5        ; SEL1
          CLR    P0.4        ; SEL2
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
    ; KKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKK计算
          MOV    4AH,#5AH  ;      ;  50MHZ X 1000000 =  2D79883D2000H (对于50MHz晶振)
          MOV    4BH,#0F3H ;      ; 100MHz X 1000000 =  5AF3107A4000H (对于100MHz晶振)
          MOV    4CH,#10H
          MOV    4DH,#7AH
          MOV    4EH,#40H
          MOV    4FH,#00H

          MOV    5AH,#00H
          MOV    5BH,#00H
          MOV    5CH,27H
          MOV    5DH,26H
          MOV    5EH,25H
          MOV    5FH,24H

          LCALL  MULNM                ;   50MHZ X 1000000 = 2D79883D2000H
          MOV    44H,54H
          MOV    45H,55H
          MOV    46H,56H
          MOV    47H,57H
          MOV    48H,58H
          MOV    49H,59H
          MOV    4AH,5AH
          MOV    4BH,5BH
          MOV    4CH,5CH
          MOV    4DH,5DH
          MOV    4EH,5EH
          MOV    4FH,5FH

          MOV    5AH,#00H
          MOV    5BH,#00H
          MOV    5CH,23H
          MOV    5DH,22H
          MOV    5EH,21H
          MOV    5FH,20H
          LCALL  DIVD1

          MOV    30H,4FH
          MOV    31H,4EH
          MOV    32H,4DH
          MOV    33H,4CH
          MOV    34H,4BH
          MOV    35H,4AH
          MOV    36H,#00H
          LCALL  HEXBCD

          MOV    16H,#0FH
          MOV    A,46H
          ANL    A,#0F0H
          CJNE   A,#00H,H46
          MOV    A,46H
          ANL    A,#0FH
          CJNE   A,#00H,L46
          MOV    A,45H
          ANL    A,#0F0H
          CJNE   A,#00H,H45
          MOV    A,45H
          ANL    A,#0FH
          CJNE   A,#00H,L45
          MOV    A,44H
          ANL    A,#0F0H
          CJNE   A,#00H,H44
          MOV    A,44H
          ANL    A,#0FH
          CJNE   A,#00H,L44
          MOV    A,43H
          ANL    A,#0F0H
          CJNE   A,#00H,H43
          MOV    A,43H
          ANL    A,#0FH
          CJNE   A,#00H,L43
          LJMP   L43Y

  H46:    LJMP   H46N
  L46:    LJMP   L46N
  H45:    LJMP   H45N
  L45:    LJMP   L45N
  H44:    LJMP   H44N
  L44:    LJMP   L44N
  H43:    LJMP   H43N
  L43:    LJMP   L43N

  ; 00000000000000000000000000000
  L43Y:   MOV    A,40H                             ; 显示
          ANL    A,#0FH
          MOV    10H,A
          MOV    A,40H
          ANL    A,#0F0H
          SWAP   A
          MOV    11H,A
          MOV    A,41H
          ANL    A,#0FH
          MOV    12H,A
          MOV    A,41H
          ANL    A,#0F0H
          SWAP   A
          MOV    13H,A
          MOV    A,42H
          ANL    A,#0FH
          MOV    14H,A
          MOV    A,42H
          ANL    A,#0F0H
          SWAP   A
          MOV    15H,A
          MOV    16H,#00H
          MOV    0AH,#40H
          LJMP   TESTF ; RET
   ; PPPPPPPPPPPPPPPPPPPPPPPPPPPPPP

  L43N:   MOV    A,40H
          ANL    A,#0FH
          MOV    10H,A
          MOV    A,40H                             ; 显示
          ANL    A,#0F0H
          SWAP   A
          MOV    11H,A
          MOV    A,41H
          ANL    A,#0FH
          MOV    12H,A
          MOV    A,41H
          ANL    A,#0F0H
          SWAP   A
          MOV    13H,A
          MOV    A,42H
          ANL    A,#0FH
          MOV    14H,A
          MOV    A,42H
          ANL    A,#0F0H
          SWAP   A
          MOV    15H,A
          MOV    A,43H
          ANL    A,#0FH
          MOV    16H,A
          MOV    0AH,#40H
          LJMP   TESTF ;RET
  ; UUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUU
  H43N:   MOV    A,40H
          ANL    A,#0F0H
          SWAP   A
          MOV    10H,A
          MOV    A,41H                             ; 显示
          ANL    A,#0FH
          MOV    11H,A
          MOV    A,41H
          ANL    A,#0F0H
          SWAP   A
          MOV    12H,A
          MOV    A,42H
          ANL    A,#0FH
          MOV    13H,A
          MOV    A,42H
          ANL    A,#0F0H
          SWAP   A
          MOV    14H,A
          MOV    A,43H
          ANL    A,#0FH
          MOV    15H,A
          MOV    A,43H
          ANL    A,#0F0H
          SWAP   A
          MOV    16H,A
          MOV    0AH,#20H
          LJMP   TESTF ;RET
  ; PPPPPPPPPPPPPPPPPPPPPPPPPPPPPP
  L44N:   MOV    A,41H
          ANL    A,#0FH
          MOV    10H,A
          MOV    A,41H                             ; 显示
          ANL    A,#0F0H
          SWAP   A
          MOV    11H,A
          MOV    A,42H
          ANL    A,#0FH
          MOV    12H,A
          MOV    A,42H
          ANL    A,#0F0H
          SWAP   A
          MOV    13H,A
          MOV    A,43H
          ANL    A,#0FH
          MOV    14H,A
          MOV    A,43H
          ANL    A,#0F0H
          SWAP   A
          MOV    15H,A
          MOV    A,44H
          ANL    A,#0FH
          MOV    16H,A
          MOV    0AH,#10H
          LJMP   TESTF ;RET
  ; UUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUU
  H44N:   MOV    A,41H
          ANL    A,#0F0H
          SWAP   A
          MOV    10H,A
          MOV    A,42H                             ; 显示
          ANL    A,#0FH
          MOV    11H,A
          MOV    A,42H
          ANL    A,#0F0H
          SWAP   A
          MOV    12H,A
          MOV    A,43H
          ANL    A,#0FH
          MOV    13H,A
          MOV    A,43H
          ANL    A,#0F0H
          SWAP   A
          MOV    14H,A
          MOV    A,44H
          ANL    A,#0FH
          MOV    15H,A
          MOV    A,44H
          ANL    A,#0F0H
          SWAP   A
          MOV    16H,A
          MOV    0AH,#08H
          LJMP   TESTF ;RET
; LLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLL
  L45N:   MOV    A,42H
          ANL    A,#0FH
          MOV    10H,A
          MOV    A,42H                             ; 显示
          ANL    A,#0F0H
          SWAP   A
          MOV    11H,A
          MOV    A,43H
          ANL    A,#0FH
          MOV    12H,A
          MOV    A,43H
          ANL    A,#0F0H
          SWAP   A
          MOV    13H,A
          MOV    A,44H
          ANL    A,#0FH
          MOV    14H,A
          MOV    A,44H
          ANL    A,#0F0H
          SWAP   A
          MOV    15H,A
          MOV    A,45H
          ANL    A,#0FH
          MOV    16H,A
          MOV    0AH,#04H
          LJMP   TESTF ;RET
  ; UUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUU
  H45N:   MOV    A,42H
          ANL    A,#0F0H
          SWAP   A
          MOV    10H,A
          MOV    A,43H                             ; 显示
          ANL    A,#0FH
          MOV    11H,A
          MOV    A,43H
          ANL    A,#0F0H
          SWAP   A
          MOV    12H,A
          MOV    A,44H
          ANL    A,#0FH
          MOV    13H,A
          MOV    A,44H
          ANL    A,#0F0H
          SWAP   A
          MOV    14H,A
          MOV    A,45H
          ANL    A,#0FH
          MOV    15H,A
          MOV    A,45H
          ANL    A,#0F0H
          SWAP   A
          MOV    16H,A
          MOV    0AH,#02H
          LJMP   TESTF ;RET ;
  ; LLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLL
  L46N:   MOV    A,43H
          ANL    A,#0FH
          MOV    10H,A
          MOV    A,43H                             ; 显示
          ANL    A,#0F0H
          SWAP   A
          MOV    11H,A
          MOV    A,44H
          ANL    A,#0FH
          MOV    12H,A
          MOV    A,44H
          ANL    A,#0F0H
          SWAP   A
          MOV    13H,A
          MOV    A,45H
          ANL    A,#0FH
          MOV    14H,A
          MOV    A,45H
          ANL    A,#0F0H
          SWAP   A
          MOV    15H,A
          MOV    A,46H
          ANL    A,#0FH
          MOV    16H,A
          MOV    0AH,#01H
          LJMP   TESTF ;RET
          ; UUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUU
  H46N:   MOV    A,43H
          ANL    A,#0F0H
          SWAP   A
          MOV    10H,A
          MOV    A,44H                             ; 显示
          ANL    A,#0FH
          MOV    11H,A
          MOV    A,44H
          ANL    A,#0F0H
          SWAP   A
          MOV    12H,A
          MOV    A,45H
          ANL    A,#0FH
          MOV    13H,A
          MOV    A,45H
          ANL    A,#0F0H
          SWAP   A
          MOV    14H,A
          MOV    A,46H
          ANL    A,#0FH
          MOV    15H,A
          MOV    A,46H
          ANL    A,#0F0H
          SWAP   A
          MOV    16H,A
          MOV    0AH,#60H
          LJMP   TESTF ;RET ;
; JJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJ
JM47:
          MOV    A,47H
          ANL    A,#0FH
          MOV    16H,A

          MOV    A,46H
          ANL    A,#0F0H
          SWAP   A
          MOV    15H,A
          MOV    A,46H
          ANL    A,#0FH
          MOV    14H,A

          MOV    A,45H
          ANL    A,#0F0H
          SWAP   A
          MOV    13H,A
          MOV    A,45H
          ANL    A,#0FH
          MOV    12H,A

          MOV    A,44H
          ANL    A,#0F0H
          SWAP   A
          MOV    11H,A
          MOV    A,44H
          ANL    A,#0FH
          MOV    10H,A

          MOV    0AH,#70H

          LJMP   TESTF ;
         
; JJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJ
; YYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYY;   测脉宽
;   测脉宽
WITH:     LCALL DIRR0
          LCALL  DELAY2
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

          CLR    P0.6        ; SEL0 ： 读标准频率数

          CLR    P0.5        ; SEL1
          CLR    P0.4        ; SEL2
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
          MOV    4AH,#00H
          MOV    4BH,#00H
          MOV    4CH,#00H
          MOV    4DH,#00H
          MOV    4EH,#00H
          MOV    4FH,#64H    ;    X 100  =  64H

          MOV    5AH,#00H
          MOV    5BH,#00H
          MOV    5CH,23H
          MOV    5DH,22H
          MOV    5EH,21H
          MOV    5FH,20H
          LCALL  MULNM
          MOV    44H,54H
          MOV    45H,55H
          MOV    46H,56H
          MOV    47H,57H
          MOV    48H,58H
          MOV    49H,59H
          MOV    4AH,5AH
          MOV    4BH,5BH
          MOV    4CH,5CH
          MOV    4DH,5DH
          MOV    4EH,5EH
          MOV    4FH,5FH

          MOV    5AH,#00H
          MOV    5BH,#00H
          MOV    5CH,#00H
          MOV    5DH,#00H
          MOV    5EH,#00H
          MOV    5FH,#64H
          LCALL  DIVD1
          MOV    30H,4FH
          MOV    31H,4EH
          MOV    32H,4DH
          MOV    33H,4CH
          MOV    34H,4BH
          MOV    35H,4AH
          MOV    36H,#00H
          LCALL  HEXBCD

          MOV    A,44H
          ANL    A,#0FH
          CJNE   A,#00H,LL44
          MOV    A,43H
          ANL    A,#0F0H
          CJNE   A,#00H,HH43
          LJMP   LL43Y
LL44:     LJMP   LL44N
HH43:     LJMP   HH43N


; PPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPP
LL43Y:    MOV    A,40H
          ANL    A,#0FH
          MOV    10H,A
          MOV    A,40H
          ANL    A,#0F0H
          SWAP   A
          MOV    11H,A

          MOV    A,41H
          ANL    A,#0FH
          MOV    12H,A
          MOV    A,41H
          ANL    A,#0F0H
          SWAP   A
          MOV    13H,A

          MOV    A,42H
          ANL    A,#0FH
          MOV    14H,A
          MOV    A,42H
          ANL    A,#0F0H
          SWAP   A
          MOV    15H,A

          MOV    A,43H
          ANL    A,#0FH
          MOV    16H,A
          MOV    0AH,#04H
          LJMP   WITH ; RET
; PPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPP
HH43N:    MOV    A,40H
          ANL    A,#0F0H
          SWAP   A
          MOV    10H,A

          MOV    A,41H
          ANL    A,#0FH
          MOV    11H,A
          MOV    A,41H
          ANL    A,#0F0H
          SWAP   A
          MOV    12H,A

          MOV    A,42H
          ANL    A,#0FH
          MOV    13H,A
          MOV    A,42H
          ANL    A,#0F0H
          SWAP   A
          MOV    14H,A

          MOV    A,43H
          ANL    A,#0FH
          MOV    15H,A
          MOV    A,43H
          ANL    A,#0F0H
          SWAP   A
          MOV    16H,A
          MOV    0AH,#02H
          LJMP   WITH ; RET
; PPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPP
LL44N:    MOV    A,41H
          ANL    A,#0FH
          MOV    10H,A
          MOV    A,41H
          ANL    A,#0F0H
          SWAP   A
          MOV    11H,A

          MOV    A,42H
          ANL    A,#0FH
          MOV    12H,A
          MOV    A,42H
          ANL    A,#0F0H
          SWAP   A
          MOV    13H,A

          MOV    A,43H
          ANL    A,#0FH
          MOV    14H,A
          MOV    A,43H
          ANL    A,#0F0H
          SWAP   A
          MOV    15H,A

          MOV    A,44H
          ANL    A,#0FH
          MOV    16H,A
          MOV    0AH,#80H
          LJMP   WITH ; RET
; LLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLL

; 测占空比
RATO:     LCALL DIRR0
          LCALL  DELAY2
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

          CLR    P0.6        ; SEL0 ： 读标准频率数

          CLR    P0.5        ; SEL1
          CLR    P0.4        ; SEL2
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

          MOV    4AH,#00H  ;
          MOV    4BH,#00H
          MOV    4CH,#00H
          MOV    4DH,#00H
          MOV    4EH,#03H
          MOV    4FH,#0E8H   ;    X 1000  =  3E8H

          MOV    5AH,#00H
          MOV    5BH,#00H
          MOV    5CH,23H
          MOV    5DH,22H
          MOV    5EH,21H
          MOV    5FH,20H
          LCALL  MULNM
          MOV    44H,54H
          MOV    45H,55H
          MOV    46H,56H
          MOV    47H,57H
          MOV    48H,58H
          MOV    49H,59H
          MOV    4AH,5AH
          MOV    4BH,5BH
          MOV    4CH,5CH
          MOV    4DH,5DH
          MOV    4EH,5EH
          MOV    4FH,5FH

          MOV    5AH,#00H
          MOV    5BH,#00H
          MOV    5CH,27H
          MOV    5DH,26H
          MOV    5EH,25H
          MOV    5FH,24H
          LCALL  DIVD1
          MOV    30H,4FH
          MOV    31H,4EH
          MOV    32H,4DH
          MOV    33H,4CH
          MOV    34H,4BH
          MOV    35H,4AH
          MOV    36H,#00H
          LCALL  HEXBCD

; PPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPP
          MOV    A,40H
          ANL    A,#0FH
          MOV    11H,A
          MOV    A,40H
          ANL    A,#0F0H
          SWAP   A
          MOV    12H,A

          MOV    A,41H
          ANL    A,#0FH
          MOV    13H,A
          MOV    A,41H
          ANL    A,#0F0H
          SWAP   A
          MOV    14H,A

          MOV    0AH,#04H

          MOV    15H,#0AH
          LJMP   RATO ; RET
  ; JJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJ; 测相位差


;  kkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkk
  DIVD1:  NOP             ; 2N BYTE / N BYTE = N BYTE ,HERE N=3 IN 31H
	  MOV	30H,#0CH  ; (4A,4B,4C,4D,4E,4FH)/(5D,5E,5FH)=(4D,4E,4FH)
	  MOV	31H,#06H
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

 COMP2:   MOV	R1,#ADA   ; TAKING CPL BYTE NUM. N IS IN 30H
	  MOV	R2,AD0
 COMP2B:  SETB	C
 COMP2L:  MOV	A,@R1
	  CPL	A
	  ADDC	A,#00H
	  MOV	@R1,A
	  DEC	R1
	  DJNZ	R2,COMP2L
	  RET

 ADDMB:   MOV   R2,AD0      ; NO SIGN N BYTES ADDS N BYTES
	  MOV	R0,#ADA     ; (......4FH)+(......5FH)=(......4FH)
	  MOV	R1,#ADB
 ADDMBB:  CLR	C
 ADDL:	  MOV	A,@R0
	  ADDC	A,@R1
	  MOV	@R0,A
	  DEC	R0
	  DEC	R1
	  DJNZ	R2,ADDL
	  RET

 SUBMB:   MOV	R2,AD0	  ; NO SIGN N BYTES MINUSE N BYTES
	  MOV	R0,#ADA   ; (......4FH)-(......5FH)=(......4FH)
	  MOV	R1,#ADB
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
	  MOV	31H,#06H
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


;  PPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPP

  DIRR0:  MOV   A,11H
          SWAP  A
          ADD   A,10H
          MOV   P1,A
          SETB  P2.0
          CLR   P2.0
          SETB  P2.0

          MOV   A,13H
          SWAP  A
          ADD   A,12H
          MOV   P1,A
          SETB  P2.1
          CLR   P2.1
          SETB  P2.1

          MOV   A,15H
          SWAP  A
          ADD   A,14H
          MOV   P1,A
          SETB  P2.2
          CLR   P2.2
          SETB  P2.2

          MOV   A,17H
          SWAP  A
          ADD   A,16H
          MOV   P1,A
          SETB  P2.3
          CLR   P2.3
          SETB  P2.3

          MOV   A,0AH
          CLR   C
          MOV   P1,A
          SETB  P2.4
          CLR   P2.4
          SETB  P2.4

          RET
;  LLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLL

KKEYI:	  LCALL KKS1	   ; KEY SCANNING PROG
          JNZ   KLK1       ;  有键盘, 转跳 KLK1
  KN1:	  LCALL DELAY
          LCALL DELAY
          LCALL DIRR0
          SJMP  KKEYI      ;  无键,转跳 KKEYI 继续测键

KLK1:	  LCALL DELAY
          LCALL DELAY
          LCALL KKS1
          JNZ   KLK2       ;  确实有键,转跳至 KLK2
          LCALL DELAY
          SJMP  KKEYI

KLK2:	  NOP		      ; THERE IS KEYI
          JB    P1.0,NOK1
          MOV   A,#00H
          LJMP  GOHM
NOK1:     NOP
          JB    P1.1,NOK2
          MOV   A,#01H
          LJMP  GOHM
NOK2:     NOP
          JB    P1.2,NOK3
          MOV   A,#02H
          LJMP  GOHM
NOK3:     NOP
          JB    P1.3,NOK4
          MOV   A,#03H
          LJMP  GOHM
NOK4:     NOP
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
          JB    P1.7,KLK1
          MOV   A,#07H


GOHM:     PUSH   ACC
KLK3:	  LCALL DELAY
          LCALL KKS1
          JNZ   KLK3
          LCALL DELAY
          LCALL KKS1
          JNZ   KLK3
          POP   ACC
          RET

 KKS1:
          MOV   A,P1
          CPL   A
          RET       ;  IF THERE IS KEYING THEN A =/= 0
 ; TTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTT
 NL0:   MOV   R0,#10H
        MOV   R1,#0EH
CLRRT:  MOV   @R0,#12H
        INC   R0
        DJNZ  R1,CLRRT
        RET





  SOFT1:  MOV	A,23H
	  ANL	A,#0FH
      MOV   10H,A
	  MOV	A,23H
	  ANL	A,#0F0H
	  SWAP	A
      MOV   11H,A
	  MOV	A,24H
	  ANL	A,#0FH
      MOV   12H,A
	  MOV	A,24H
	  ANL	A,#0F0H
	  SWAP	A
      MOV   13H,A
	  MOV	A,25H
	  ANL	A,#0FH
      MOV   14H,A
	  MOV	A,25H
	  ANL	A,#0F0H
	  SWAP	A
      MOV   15H,A
	  RET




; EEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEE


 BCDHEX : NOP		       ; N BYTES COMPRESSED BCD CODES TO M BYTES HEX CODES
	  MOV	     30H,#07H  ; HERE N=M=7	   BCD(49,4A,4B,4C,4D,4E,4FH)--HEX(49,4A,4B,4C,5D,5E,5FH)
	  MOV	     31H,#07H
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

;LCD LCD LCD LCD LCD LCD

RS	EQU	P3.2
RW	EQU	P3.3
E	EQU	P3.4
DAT	EQU	30H
DAT1	EQU	31H


START2:
	MOV	DAT,#01H	;CLEAR
	ACALL	ENABLE
	MOV	DAT,#38H ;8bit 2 Rol 5*7
	ACALL	ENABLE
	MOV	DAT,#0FH	;OPEN LCD
	ACALL	ENABLE
	MOV	DAT,#06H	;LEFT TO RIGHT
	ACALL	ENABLE
	MOV	R3,#2
	MOV	DAT,#080H ;First Addr
	ACALL	ENABLE
	MOV	DAT1,#30H
	ACALL	DSP0
	MOV	DAT,#0C0H
	ACALL	ENABLE
	MOV	DAT1,#61H
	ACALL	DSP0
HERE: 	RET      ;  SJMP	HERE
DSP0:
	MOV	R2,#16
DSP1:	ACALL	RDY
	MOV	P1,DAT1
	SETB	RS
	CLR	RW
        nop
	CLR	E
        nop
	SETB	E
	INC	DAT1
	DJNZ	R2,DSP1
	RET
ENABLE:	ACALL	RDY
	MOV	P1,#0FFH
	CLR	RS
	CLR	RW
	MOV	P1,DAT
	CLR	E
        nop
	SETB	E
	RET

RDY:	MOV	P1,#0FFH
	CLR	RS
	SETB	RW
	CLR	E
        nop
	SETB	E

        MOV   R1,#0FH
DDT8:   MOV   R0,#0FFH
DDT7:   DJNZ  R0,DDT7
        DJNZ  R1,DDT8
	  RET



          END
