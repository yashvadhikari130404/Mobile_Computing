N = 10 ^ 6 ;
rand('state',100) ;
randn('state',200) ;

ip = rand(1,N) > 0.5 ;
s = 2 * ip -1 ;
n = 1/sqrt(2) * [(randn(1,N) + j * randn(1,N))] ;
EB_NO_DB = [-3:10];
for ii = 1 :  length(EB_NO_DB)
    y = s + 10^(-EB_NO_DB(ii)/20) * n ;
    ip_hat = real(y) > 0 ;

    nErr(ii) = size(find([ip - ip_hat]),2) ;
end

simBerr = nErr/N ;
theoryBerr = 0.5 * erfc(sqrt(10.^(EB_NO_DB/10))) ;

close all ;
figure ;
semilogy(EB_NO_DB,simBerr,'mx-') ;
hold on ;
semilogy(EB_NO_DB,theoryBerr,'b-') ;
axis([-3 10 10^-5 0.5]) ;
grid on ;
legend('Simulated BER','Theoretical BER') ;
xlabel('E_b/N_0 (dB)') ;
ylabel('Bit Error Rate') ;
title('BER curve for BPSK modulation') ;


%for rayleigh fading channel
EBNO_DB = 0:2:35 ;
nErr_ray = zeros(1,length(EBNO_DB)) ;
for ii = 1 : length(EBNO_DB)
    h = 1/sqrt(2) * [(randn(1,N) + j * randn(1,N))] ;
    n = 1/sqrt(2) * [(randn(1,N) + j * randn(1,N))] ;
    y = h .* s + 10^(-EBNO_DB(ii)/20) * n ;
    yhat = y ./ h ;
    ip_hat = real(yhat) > 0 ;
    nErr_ray(ii) = sum(ip ~= ip_hat) ;
end
simBerr_ray = nErr_ray/N ;
theoryBerr_ray = 0.5 * (1 - sqrt(10.^(EBNO_DB/10)./(10.^(EBNO_DB/10)+1))) ;
theoryBerr_awgn = 0.5 * erfc(sqrt(10.^(EBNO_DB/10))) ;

figure ;
semilogy(EBNO_DB,theoryBerr_awgn,'d-')
hold on ;
semilogy(EBNO_DB,theoryBerr_ray,'s-')
semilogy(EBNO_DB,simBerr_ray,'x-') ;
axis([0 35 10^-5 0.5]) ;
grid on ;
legend('AWGN theory','Rayleigh theory','Rayleigh simulated') ;
xlabel('E_b/N_0 (dB)') ;
ylabel('Bit Error Rate') ;
title('BER for BPSK modulation in rayleigh fading channel') ;