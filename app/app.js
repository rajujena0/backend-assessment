const express = require('express');
const app = express();

app.get('/', (req, res) => {
  res.send(`
    <!DOCTYPE html>
    <html>
    <head>
      <title>DevOps Pipeline</title>
      <style>
        body {
          font-family: Arial, sans-serif;
          background: linear-gradient(135deg, #1e3c72, #2a5298);
          color: white;
          text-align: center;
          padding-top: 100px;
        }
        .container {
          background: rgba(0,0,0,0.5);
          padding: 40px;
          border-radius: 10px;
          display: inline-block;
        }
        h1 {
          color: #00ffcc;
        }
        p {
          font-size: 18px;
        }
      </style>
    </head>
    <body>
      <div class="container">
        <h1>🚀 DevOps Pipeline is Running</h1>
        <p>This application is successfully deployed using CI/CD, Docker, and Terraform.</p>
        <hr>
        <h2>👨‍💻 About Me</h2>
        <p><strong>Raju Jena</strong></p>
        <p>DevOps Engineer | Cloud & Backend Enthusiast</p>
        <p>Skilled in CI/CD, Docker, Terraform, AWS, and Automation</p>
      </div>
    </body>
    </html>
  `);
});

app.listen(3000, () => {
  console.log('Server running on port 3000');
});
