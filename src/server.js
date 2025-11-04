require('dotenv').config();
const app = require('./app');
const connectDB = require('./config/db');
const redisClient = require('./config/redis');

const PORT = process.env.PORT || 3000;

connectDB();
redisClient.connect();

app.listen(PORT, () => {
  console.log(`Server running on port ${PORT}`);
}); 