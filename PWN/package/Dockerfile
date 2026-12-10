FROM ubuntu:22.04

RUN apt-get update && apt-get install -y socat && rm -rf /var/lib/apt/lists/*

RUN useradd -m ctf
WORKDIR /home/ctf

COPY dist/chall /home/ctf/chall
COPY flag.txt /home/ctf/flag.txt

RUN chmod 755 /home/ctf/chall && \
    chmod 644 /home/ctf/flag.txt && \
    chown root:root /home/ctf/chall /home/ctf/flag.txt

# flag.txt chỉ đọc được bởi binary chall (setuid không cần vì flag để chmod 644,
# nhưng nếu muốn chặt hơn: đặt setuid root cho chall và chmod 600 flag.txt)

EXPOSE 9999

CMD ["socat", "-T30", "TCP-LISTEN:9999,reuseaddr,fork", "EXEC:/home/ctf/chall,pty,stderr,setsid,sigint,sane"]
