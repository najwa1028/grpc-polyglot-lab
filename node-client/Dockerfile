FROM node:20-alpine
WORKDIR /app/node-client

COPY node-client/package*.json ./
RUN npm install

COPY node-client/client.js .
COPY user.proto /app/user.proto

CMD ["node", "client.js"]