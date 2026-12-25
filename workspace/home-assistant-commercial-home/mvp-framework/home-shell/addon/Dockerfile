# 阶段 4 细化说明：
# HAOS Add-on 的构建上下文仅限本目录（home-shell/addon/）。
# 目前是占位骨架，落地时需要二选一：
#   1) 把 backend/ 与 frontend/ 的构建产物复制到本目录（app/ + static/）；
#   2) 改用一个已发布的 home-shell 镜像作为基础镜像。
# 应用必须监听 0.0.0.0:8099（与 config.yaml 的 ingress_port 一致），
# 页面与接口使用相对 URL。

ARG BUILD_FROM
FROM ${BUILD_FROM}

WORKDIR /app
COPY app /app/app
COPY static /app/static
COPY run.sh /app/run.sh
RUN chmod +x /app/run.sh

EXPOSE 8099
CMD ["/app/run.sh"]
