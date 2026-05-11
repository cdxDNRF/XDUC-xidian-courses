% PCA主成分分析 —— 对ColorHistogram.asc数据集
% 输出：(1) 原始方差  (2) 降维方差(1-31维)  (3) 重构MSE(1-31维)

clear; clc;

%% 1. 加载数据并中心化
rawdata = load('ColorHistogram.asc');
X = rawdata(:, 2:33);         % 去掉第一列编号
[n, d] = size(X);             % n=68040样本, d=32维

mu = mean(X);                 % 每列均值
Xc = X - mu;                  % 中心化（样本去均值），每个元素减去它所在列的均值，使每列均值变为0

%% 2. 协方差矩阵 + 特征分解
C = (Xc' * Xc) / n;           % 协方差矩阵 (d*d)
[V, D] = eig(C);              % 特征分解：V是特征向量，D是特征值对角阵；特征值越大表示信息越多，越分散
[lambda, idx] = sort(diag(D), 'descend');  % 特征值降序排列    
V = V(:, idx);                % 特征向量对应降序重排

%% 3. 计算三个输出指标
total_var = sum(lambda);      % (1) 原始方差

fprintf('========== PCA 主成分分析结果 ==========\n');
fprintf('样本数: %d, 原始维度: %d\n\n', n, d);
fprintf('(1) PCA前原始方差: %.8f\n\n', total_var);
fprintf('(2)+(3) 1~31维降维结果:\n');
fprintf('%4s  %12s  %10s  %14s\n', 'k', '降维方差', '保留%', '重构MSE');
fprintf('%s\n', repmat('-', 1, 50));

for k = 1:(d-1)
    % 投影矩阵：前k个特征向量
    W = V(:, 1:k);
    % 投影（降维）原始中心化数据投影到新空间（n*k）
    Z = Xc * W;                    
    % 重构：从降维数据还原回原始空间（n*d)
    X_recon = Z * W' + mu;        

    % (2) 降维方差 = 前k个特征值之和
    reduced_var = sum(lambda(1:k));
    % (3) 重构均方误差
    mse = mean((X - X_recon).^2, 'all');

    fprintf('%4d  %12.8f  %9.2f%%  %14.8e\n', ...
            k, reduced_var, reduced_var/total_var*100, mse);
end
