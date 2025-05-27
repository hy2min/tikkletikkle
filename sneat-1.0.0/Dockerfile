# --- Production Only ---
FROM nginx:stable-alpine

# 로컬에서 빌드한 dist를 nginx로 복사 (주의: COPY는 로컬 기준)
COPY ./dist /usr/share/nginx/html

# 필요 시 custom Nginx 설정도 복사
COPY default.conf /etc/nginx/conf.d/default.conf

EXPOSE 80
CMD ["nginx", "-g", "daemon off;"]