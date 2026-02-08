const { spawn } = require('child_process');
const path = require('path');

console.log('Starting frontend server...');

// Start the Next.js development server
const frontend = spawn('npm', ['run', 'dev'], {
  cwd: path.join(__dirname, 'frontend'),
  stdio: 'inherit',
  shell: true
});

frontend.on('close', (code) => {
  console.log(`Frontend server exited with code ${code}`);
});

frontend.on('error', (err) => {
  console.error('Failed to start frontend server:', err);
});

console.log('Frontend server started on http://localhost:3000');