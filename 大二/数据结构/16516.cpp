def solve(n):
    # 初始化队列，队列中的元素是1到n
    queue = list(range(1, n + 1))
    round_count = 1  # 从第一轮开始
    
    while len(queue) > 3:
        new_queue = []
        
        # 根据当前轮次选择要淘汰的倍数
        if round_count % 2 == 1:
            # 这是2的倍数的轮次
            for i in queue:
                if i % 2 != 0:  # 保留不是2的倍数的人
                    new_queue.append(i)
        else:
            # 这是3的倍数的轮次
            for i in queue:
                if i % 3 != 0:  # 保留不是3的倍数的人
                    new_queue.append(i)
        
        # 更新队列和轮次
        queue = new_queue
        round_count += 1
    
    # 输出最终剩下的队列中的人
    print(" ".join(map(str, queue)))

# 输入
n = int(input())
solve(n)

