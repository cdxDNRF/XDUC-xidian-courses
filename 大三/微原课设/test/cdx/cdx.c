#define IO244	0x0230		//244(16位)片选
#define IO273	0x0230		//273(16位)片选
#define IO273B  0x0231      //不知道能不能选出高八位？
 
#define COM_ADDR	0x263
#define T0_ADDR		0x260
#define T1_ADDR		0x261
 
#define u8	unsigned char 
#define u16	unsigned int 
 
 
#define ISD1420_AD1	0x00			//0、4号键录放音起始地址,每次录、放音5s
#define ISD1420_AD2	0x08			//1、5号键录放音起始地址
#define ISD1420_AD3	0x10			//2、6号键录放音起始地址
#define ISD1420_AD4	0x18			//3、7号键录放音起始地址
#define ISD1420_AD5	0x20			//0、4号键录放音起始地址,每次录、放音5s
#define ISD1420_AD6	0x28			//1、5号键录放音起始地址
#define ISD1420_AD7	0x30			//2、6号键录放音起始地址
#define ISD1420_AD8	0x38
#define ISD1420_AD9	0x40			//0、4号键录放音起始地址,每次录、放音5s
#define ISD1420_AD10	0x48			//1、5号键录放音起始地址
#define ISD1420_AD11	0x50			//2、6号键录放音起始地址
#define ISD1420_AD12	0x58			//3、7号键录放音起始地址
#define ISD1420_AD13    0x60//语音提醒功能录音地址
 
 
#define I8255_Ctr	0x273			//8255控制端口地址
#define I8255_PA	0x270			//键盘数据输入口
#define I8255_PB	0x271	  		//录放音地址/操作模式输入地址,0F000H接CS1 
#define I8255_PC	0x272			//ISD1420控制输出口
 
extern char inportb( unsigned int );							//读I/O
extern int inportw( unsigned int );
extern void outportw( unsigned int, int );
extern void outportb( unsigned int, char);
 
u16 hour=0,minute=0,second=0,half=0;
u16 now=0;
u16 nowzone=0;//当前时区
u16 nextzone=1;//下一时区
u16 memhour,memminute,memsecond,memhalf;
int flag=-1;//记录计时器状态，flag为-1表示下次按下开始计时，否则为恢复原数字钟
 
 
u8 KeepMode;
 
u8 Delay_025S()
{
	u8 keyResult;
	u16 i = 16000;
	while (i--) {;}
	i = 16000;
	while (i--) {;}
	return 1;
}
 
void Delay50ms()
{
	u16 i = 6600;
	while (--i) {;}
}
 
u8 stopISD()
{
	u8 i = (KeepMode & 0xfb);//11111011 
	outportb(I8255_PC, i);					//PLAYL:一个负脉冲停止放音
	i |= 4;
	outportb(I8255_PC, i);
	i |= 3;					
	outportb(I8255_PC, i);					//1->REC,PLAYE, 关闭所有操作指令
	KeepMode = i;
//	outportb(I8255_PB, 0);					//允许手动录放音,当A6,A7为高时，无法手动放音
	Delay50ms();
	Delay50ms();
	Delay50ms();
	return 1;
}
 
void delay(u16 ms)
{
	u16 i;
	while(ms--)
	{
		i = 100;
		do
		{;}while(--i);
	}
}
 
void init8253(){
    outportb( COM_ADDR, 0x35);		//计数器T0设置在模式2状态,BCD码计数
	outportb( T0_ADDR, 0);
	outportb( T0_ADDR, 0x10);		//CLK0/1000
	outportb( COM_ADDR, 0x77);		//计数器T1为模式3状态，输出方波,BCD码计数
	outportb( T1_ADDR, 0);
	outportb( T1_ADDR, 0x10);		//CLK1/1000
}
 
void init8255(){
    outportb(I8255_Ctr, 0x90);
    return;
}
 
void initISD()
{
	outportb(I8255_PC, 7);//0111					//语音模块初始化，关闭录放音功能
	KeepMode = 7;							
	outportb(I8255_PB, 0);					//允许手动录放音,当A6,A7为高时，无法手动放音
}
 
u16 isNextHalfSecond(u16 n){
    u16 i=n&1;
    if(now==0&&i!=0){
        now=1;
        return 1;
    }
    else{
        now=i;
        return 0;
    }
}
 
void playISD(u8 startadr)
{
	u8 i;
	stopISD();								//暂停之前的录放音操作
	outportb(I8255_PB, startadr);			//设置放音起始地址
	i = KeepMode & 0xfd;
	outportb(I8255_PC, i);					//0->PLAYE 开始放音,边沿放音模式
	i |= 2;
	outportb(I8255_PC, i);
	KeepMode = i;
}
 
void KEY_PLAY(u8 startadr)
{
	u8 keyResult;
	u16 count = 4;
	playISD(startadr);							//调用录音子程序
	while (count--)
	{
		Delay_025S();					//延时
	}
	return;
}
 
        void readtime(int hour){
            switch (hour)
                {
                case 0:
			case 12:
                    KEY_PLAY(ISD1420_AD1);//不要管switch里的注释		//0号键录音首地址
                    break;
                case 1:
			case 13:
                    KEY_PLAY(ISD1420_AD2);		//1号键录音首地址
                    break;
                case 2:
 			case 14:
                    KEY_PLAY(ISD1420_AD3);		//2号键录音首地址
                    break;
                case 3:
			case 15:
                    KEY_PLAY(ISD1420_AD4);		//3号键录音首地址
                    break;
                case 4:
			case 16:
                    KEY_PLAY(ISD1420_AD5);		//4号键放音首地址
                    break;
                case 5:
 			case 17:
                    KEY_PLAY(ISD1420_AD6);		//5号键放音首地址
                    break;
                case 6:
			case 18:
                    KEY_PLAY(ISD1420_AD7);		//6号键放音首地址
                    break;
                case 7:
			case 19:
                    KEY_PLAY(ISD1420_AD8);		//7号键放音首地址
                    break;
                case 8:
			case 20:
                    KEY_PLAY(ISD1420_AD9);		//0号键录音首地址
                    break;
                case 9:
			case 21:
                    KEY_PLAY(ISD1420_AD10);		//1号键录音首地址
                    break;
                case 10:
			case 22:
                    KEY_PLAY(ISD1420_AD11);		//2号键录音首地址
                    break;
                case 11:
			case 23:
                    KEY_PLAY(ISD1420_AD12);		//3号键录音首地址
                    break;
                }
        }
 
void addTime(){
    if(half==0){
        half=1;
    }
    else{
        half=0;
        if(second!=59){
            second++;
        }
        else{
            second=0;
            if(minute!=59){
                minute++;
            }
            else{
                minute=0;
                hour=(hour+1)%24;
                readtime(hour);
            }
        }
    }
    if(hour==1&&minute==0&&second==10&&half==0){
        KEY_PLAY(ISD1420_AD13);
    }
    return;
}
 
void showTime(){
    u16 i;
	u8 SegArray[]={0xC0, 0xF9, 0xA4, 0xB0, 0x99, 0x92, 0x82, 0xF8,
			   0x80, 0x90, 0x88, 0x83, 0xC6, 0xA1, 0x86, 0x8E, 0xFF}; 
 
    i=hour/10;
    outportb(IO273,~SegArray[i]);
    outportb(IO273B,0x7f);
    delay(5);
    outportb(IO273B,0xff);
 
    i=hour%10;
    outportb(IO273,~SegArray[i]);
    outportb(IO273B,0xbf);
    delay(5);
    outportb(IO273B,0xff);
 
    i=minute/10;
    outportb(IO273,~SegArray[i]);
    outportb(IO273B,0xdf);
    delay(5);
    outportb(IO273B,0xff);
 
    i=minute%10;
    outportb(IO273,~SegArray[i]);
    outportb(IO273B,0xef);
    delay(5);
    outportb(IO273B,0xff);
 
    i=second/10;
    outportb(IO273,~SegArray[i]);
    outportb(IO273B,0xf7);
    delay(5);
    outportb(IO273B,0xff);
 
    i=second%10;
    outportb(IO273,~SegArray[i]);
    outportb(IO273B,0xfb);
    delay(5);
    outportb(IO273B,0xff);
 
    if(half==0){
        outportb(IO273,~0x7f);
        outportb(IO273B,0xfd);
        delay(5);
        outportb(IO273B,0xff);
    }
    return;
}
 
u16 allKey(){
    u8 i;
	outportb(I8255_PB, 0x0);
	i = (~inportb(I8255_PA) & 0x3);
	return i;
}
 
u16 key()
{
    u8 i, j, keyResult;
    u8 bNoKey = 1;
    while (bNoKey)
    {
 
        if (allKey() == 0) //调用判有无闭合键函数
            continue;
 
        i = 0xfe;
        keyResult = 0;
        do
        {
            outportb(I8255_PB, i);
            j = ~inportb(I8255_PA);
            if (j & 3)
            {
                bNoKey = 0;
                if (j & 2) // 1行有键闭合
                    keyResult += 8;
            }
            else //没有键按下
            {
                keyResult++; //列计数器加1
                i = ((i << 1) | 1);
            }
        } while (bNoKey && (i != 0xff));
    }
    return keyResult; 
}
 
void recISD(u8 startadr)
{
	u8 i;
	outportb(I8255_PB, startadr);			//设置录音起始地址
	i = KeepMode & 0xfe;
	outportb(I8255_PC, i);					//REC变低，即开始录音
	KeepMode = i;
}
 
void KEY_REC(u8 startadr)
{
	u8 keyResult;
	u16 count = 4;						//录音时间长度,5s
	recISD(startadr);					//调用录音子程序
	while (count--)
	{
		Delay_025S();					//延时		if (keyResult != 0xff)
				//有键按下
	}
	stopISD();							//停止录音
	return;
}
/*
void KEY_REC(u8 startadr)
{
	u8 keyResult;
	u16 count = 4;						//录音时间长度,5s
	recISD(startadr);					//调用录音子程序
	while (count--)
	{
		Delay_025S();					//延时		if (keyResult != 0xff)
						//有键按下
	}
	stopISD();							//停止录音
	return;
}
*/
void nexthour(){
    minute=59;
    second=58;
    return;
}
 
void timeZone(){
    u16 timez[5]={0,1,-6,-8,-12};
    hour=(hour+timez[nextzone]-timez[nowzone]+24)%24;//加上时区之间的差值
    nextzone=(nextzone+1)%5;
    nowzone=(nowzone+1)%5;
    return;
}
 
void timer1(){
    if(flag==-1){
        memhour=hour;
        memminute=minute;
        memsecond=second;
        memhalf=half;
        hour=0;
        minute=0;
        second=0;
        half=0;
    }
    else{
        half+=memhalf;
        if(half>=2){
            half-=2;
            second++;
        }
        second+=memsecond;
        if(second>=60){
            second-=60;
            minute++;
        }
        minute+=memminute;
        if(minute>=60){
            minute-=60;
            hour++;
        }
        hour=(hour+memhour)%24;
    }
    flag=-flag;
    return;
}
 
void main()
{
    u16 i;
    init8253();
    init8255();
    initISD();
	while (1)
	{
	        showTime();
		i = inportw(IO244);	//读取计数器数据
		if(isNextHalfSecond(i)){
//            outportw(IO273, i);
            addTime();
            if(allKey()){
                i=key();
                switch (i)
                {
                case 0:
                    KEY_REC(ISD1420_AD1);		//0号键录音首地址
                    break;
                case 1:
                    KEY_REC(ISD1420_AD2);		//1号键录音首地址
                    break;
                case 2:
                    KEY_REC(ISD1420_AD3);		//2号键录音首地址
                    break;
                case 3:
                    KEY_REC(ISD1420_AD4);		//3号键录音首地址
                    break;
                case 4:
                    KEY_REC(ISD1420_AD5);		//4号键放音首地址
                    break;
                case 5:
                    KEY_REC(ISD1420_AD6);		//5号键放音首地址
                    break;
                case 6:
                    KEY_REC(ISD1420_AD7);		//6号键放音首地址
                    break;
                case 7:
                    KEY_REC(ISD1420_AD8);		//7号键放音首地址
                    break;
                case 8:
                    KEY_REC(ISD1420_AD9);		//0号键录音首地址
                    break;
                case 9:
                    KEY_REC(ISD1420_AD10);		//1号键录音首地址
                    break;
                case 10:
                    KEY_REC(ISD1420_AD11);		//2号键录音首地址
                    break;
                case 11:
                    KEY_REC(ISD1420_AD12);		//3号键录音首地址
                    break;
                case 12:
                    nexthour();
                    break;
                case 13:
                    KEY_REC(ISD1420_AD13); //录语音提醒  闹钟时间只能在addtime那里手动改
                    break;
                case 14:
                    timeZone();//因为时区转换的原因调整成了24小时制
                    break;
                case 15:
                    timer1();
                    break;
                }
            }
        }
	}
}
 


