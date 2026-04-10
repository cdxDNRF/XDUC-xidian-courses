#include <iostream>
#include <vector>
#include <string>
#include <map>
#include <iomanip>
#include <sstream>
#include <algorithm>
#include <cmath>

using namespace std;

// 二进制串转十进制小数
double bin2Dec(const string &bin) // 参数：const string &bin → 只读二进制字符串
{
    double dec = 0.0;
    for (size_t i = 0; i < bin.length(); i++)
    {
        if (bin[i] == '1')
        {
            dec += 1.0 / (1 << (i + 1)); // 二进制第i位（从0开始）的十进制值 = 1/(2^(i+1))
        }
    }
    return dec;
}

// 找到最短的二进制编码
string findshotBin(double low, double high)
{
    string binStr = "";
    double temp = 0.0;
    int i = 1;

    while (true)
    {
        int bit = 1;
        double val = temp + 1.0 / (1 << i) * bit; // 计算当前位为1时的十进制值：temp + 1/(2^i)

        // 如果当前位为1时的值超过区间上界→该位必须为0
        if (val > high)
        {
            bit = 0;
            binStr += '0';
        }
        // 若当前位置1得到的数恰好在区间内（即恰好大于下界），则该位置1不变，然后直接出循环
        else
        {
            if (val > low)
            {
                binStr += '1';
                break;
            }
            // 若当前位置1得到的数小于下界，则该位置1
            else
            {
                binStr += '1';
            }
        }
        // 更新temp
        temp += 1.0 / (1 << i) * bit;
        i++;
    }
    return binStr;
}

// 算术解码函数
// encodebin=编码后的二进制串；
// Arithmdic=编码字典（会动态更新区间）；
// Arithmdic_copy=原始字典副本（用于重置区间）；
// seqlen=原序列长度（解码需生成相同长度的字符串）
string ArithDecode(const string &encodebin, map<char, pair<double, double>> &Arithmdic,
                   const map<char, pair<double, double>> &Arithmdic_copy, int seqlen)
{
    string decodeStr = "";
    double encodeDec = bin2Dec(encodebin);

    for (int k = 0; k < seqlen; k++)
    {
        // 如果编码数字落在某个字符的概率区间内，则在结果中加入该字符
        for (auto &item : Arithmdic)
        {
            char seq = item.first;
            double interval_low = item.second.first;
            double interval_high = item.second.second;

            if (encodeDec >= interval_low && encodeDec < interval_high)
            {
                decodeStr += seq;

                // 更新字典中各字符的概率区间
                double temp_low = interval_low;
                double intervallen = interval_high - interval_low;

                for (auto &kv : Arithmdic)
                {
                    char key = kv.first;
                    kv.second.first = temp_low + intervallen * Arithmdic_copy.at(key).first;
                    kv.second.second = temp_low + intervallen * Arithmdic_copy.at(key).second;
                }
                break;
            }
        }
    }
    return decodeStr;
}

int main()
{
    cout << "======================算术编码=======================" << endl;

    // 读入定义的字符
    cout << "请输入要进行的编码的字符(字符之间请以空格分隔且字符长度需为1):";
    string line;
    getline(cin, line);

    vector<char> keys; // 定义向量keys，存储输入的字符（如['A','B','C','D']）
    istringstream iss(line);
    string token;
    bool valid = true;

    while (iss >> token) // 分割输入的字符串（按空格分割）
    {
        if (token.length() != 1)
        {
            valid = false;
        }
        else
        {
            keys.push_back(token[0]); // 有效则将字符加入keys
        }
    }

    while (!valid) // 如果输入无效（字符长度≠1），循环要求重新输入
    {
        cout << "输入的字符长度必须为1，请按要求重新输入:" << endl;
        keys.clear();
        getline(cin, line);
        iss.clear();
        iss.str(line);
        valid = true;
        while (iss >> token)
        {
            if (token.length() != 1)
            {
                valid = false;
            }
            else
            {
                keys.push_back(token[0]);
            }
        }
    }

    // 读入概率
    cout << "请输入对应的概率(概率之间请以空格分隔):";
    getline(cin, line);
    vector<double> values; // 定义向量values，存储概率值（如[0.1,0.4,0.2,0.3]）
    iss.clear();
    iss.str(line);
    double val;
    double sum = 0.0; // 概率总和（用于验证是否为1）

    while (iss >> val)
    {
        values.push_back(val);
        sum += val;
    }

    while (values.size() != keys.size() || fabs(sum - 1.0) > 1e-9) // 验证：概率数量≠字符数量 或 总和≠1
    {
        cout << "输入有误，概率之和应为1，请重新输入:";
        values.clear();
        sum = 0.0;
        getline(cin, line);
        iss.clear();
        iss.str(line);
        while (iss >> val)
        {
            values.push_back(val);
            sum += val;
        }
    }

    // 初始化字符概率字典
    map<char, pair<double, double>> Arithmdic; // 定义编码字典：字符 → (区间下界, 区间上界)
    map<char, pair<double, double>> Arithmdic_copy;
    int num = keys.size();

    for (int i = 0; i < num; i++) // 初始化每个字符的概率区间
    {
        if (i == 0)
        {
            Arithmdic[keys[i]] = {0.0, values[i]};
        }
        else // 后续字符：下界=前一个字符的上界，上界=前一个上界+自身概率
        {
            Arithmdic[keys[i]] = {Arithmdic[keys[i - 1]].second, Arithmdic[keys[i - 1]].second + values[i]};
        }
    }
    Arithmdic_copy = Arithmdic;

    // 读入要编码的序列
    string sequence;
    cout << "请输入要进行算术编码的序列:";
    getline(cin, sequence);

    // 输出编码字典
    cout << "编码字典如下:" << endl;
    cout << "{";
    bool first = true;
    for (const auto &kv : Arithmdic)
    {
        if (!first)
            cout << ", ";
        first = false;
        cout << "'" << kv.first << "': [" << kv.second.first << ", " << kv.second.second << "]";
    }
    cout << "}" << endl;

    //  执行算术编码
    //  初始化上下界
    double low = 0.0;
    double high = 1.0;

    for (char seq : sequence) // 遍历待编码序列的每个字符，逐步缩小区间
    {
        double interval = high - low;
        high = low + interval * Arithmdic[seq].second;
        low = low + interval * Arithmdic[seq].first;
    }

    cout << low << " " << high << endl;

    string minbin = findshotBin(low, high);
    cout << "算术编码（最短二进制编码）为:" << minbin << endl;
    cout << "对应的十进制数为:" << endl
         << bin2Dec(minbin) << endl;

    // 执行算术解码
    cout << "算术解码如下:" << endl;
    // 恢复字典
    Arithmdic = Arithmdic_copy;
    string decodestr = ArithDecode(minbin, Arithmdic, Arithmdic_copy, sequence.length());
    cout << decodestr << endl;

    // 计算解码准确率
    int correct = 0;
    for (size_t i = 0; i < sequence.length(); i++)
    {
        if (decodestr[i] == sequence[i])
        {
            correct++;
        }
    }
    cout << fixed << setprecision(2);
    cout << "解码准确率：" << 100.0 * correct / sequence.length() << "%" << endl;

    return 0;
}
