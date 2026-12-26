FROM alpine:3.19@sha256:6baf43584bcb78f2e5847d1de515f23499913ac9f12bdf834811a3145eb11ca1 AS build
LABEL maintainer="yohrannes@gmail.com"
RUN apk add --no-cache \
    git \
    gcc \
    make \
    libc-dev \
    pcre \
    pcre-dev \
    zlib \
    zlib-dev \
    openssl \
    openssl-dev \
    ca-certificates \
    curl
RUN git clone --depth 1 --branch v0.2.7 https://github.com/vozlt/nginx-module-vts.git /tmp/nginx-module-vts \
    && curl -fsSL https://nginx.org/download/nginx-1.26.3.tar.gz -o /tmp/nginx.tar.gz \
    && cd /tmp && tar -xzf nginx.tar.gz \
    && cd /tmp/nginx-1.26.3 \
    && ./configure --prefix=/etc/nginx --add-module=/tmp/nginx-module-vts \
    && make -j"$(nproc)" && make install

FROM alpine:3.19@sha256:6baf43584bcb78f2e5847d1de515f23499913ac9f12bdf834811a3145eb11ca1
LABEL maintainer="yohrannes@gmail.com"
RUN apk add --no-cache pcre zlib openssl

COPY --from=build /etc/nginx /etc/nginx
COPY ./conf.d/vts.conf /etc/nginx/conf.d/vts.conf
COPY nginx.conf /etc/nginx/conf/nginx.conf

ENV PATH="/etc/nginx/sbin:$PATH"
RUN mkdir -p /var/log/nginx /etc/nginx/conf.d && chmod -R 755 /var/log/nginx

HEALTHCHECK --interval=30s --timeout=5s --start-period=10s --retries=3 CMD ["wget", "-q", "-O", "/dev/null", "http://127.0.0.1:9001/status/format/json"]
CMD ["nginx", "-g", "daemon off;", "-c", "/etc/nginx/conf/nginx.conf"]
