FROM node:18-alpine

WORKDIR /app

COPY package.json package-lock.json* ./
RUN npm ci

COPY . .

# Build
RUN npm run build

# Expose
EXPOSE 3000

# Start
CMD ["npm", "start"]
