function piVector = piEst(P)
n = size(P,1);
A = (P - eye(n))';
A(end, :) = 1;
b = [zeros(n-1,1); 1];
piVector = (A\b)';
end