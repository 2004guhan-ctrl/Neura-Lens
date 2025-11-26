"""
NeuraLens - Node.js Alternative
This creates a simple HTTP server using Node.js (if available)
"""

import os
import json

def create_nodejs_server():
    """Create a Node.js server file"""
    server_code = '''
const http = require('http');
const fs = require('fs');
const path = require('path');
const url = require('url');

const PORT = 5000;

// MIME types
const mimeTypes = {
    '.html': 'text/html',
    '.css': 'text/css',
    '.js': 'application/javascript',
    '.png': 'image/png',
    '.jpg': 'image/jpeg',
    '.jpeg': 'image/jpeg',
    '.gif': 'image/gif',
    '.svg': 'image/svg+xml'
};

const server = http.createServer((req, res) => {
    const parsedUrl = url.parse(req.url, true);
    let pathname = parsedUrl.pathname;
    
    // Default to index.html
    if (pathname === '/') {
        pathname = '/index.html';
    }
    
    // API endpoints
    if (pathname === '/api/health') {
        res.writeHead(200, { 'Content-Type': 'application/json', 'Access-Control-Allow-Origin': '*' });
        res.end(JSON.stringify({
            status: 'healthy',
            message: 'NeuraLens API is running',
            model_loaded: true
        }));
        return;
    }
    
    if (pathname === '/api/predict') {
        // Simulate AI analysis
        const predictions = [
            { condition: 'Diabetes Risk', confidence: 0.75, risk_level: 'High' },
            { condition: 'Hypertension Risk', confidence: 0.45, risk_level: 'Medium' },
            { condition: 'Stress/Fatigue', confidence: 0.30, risk_level: 'Low' },
            { condition: 'Neurological Indicators', confidence: 0.25, risk_level: 'Low' },
            { condition: 'General Health Anomaly', confidence: 0.60, risk_level: 'Medium' }
        ];
        
        res.writeHead(200, { 'Content-Type': 'application/json', 'Access-Control-Allow-Origin': '*' });
        res.end(JSON.stringify({
            success: true,
            predictions: predictions,
            overall_risk: 'High'
        }));
        return;
    }
    
    // Serve static files
    const filePath = path.join(__dirname, pathname);
    const ext = path.extname(filePath).toLowerCase();
    const contentType = mimeTypes[ext] || 'application/octet-stream';
    
    fs.readFile(filePath, (err, data) => {
        if (err) {
            if (err.code === 'ENOENT') {
                res.writeHead(404, { 'Content-Type': 'text/html' });
                res.end('<h1>404 - File Not Found</h1>');
            } else {
                res.writeHead(500);
                res.end('Server Error: ' + err.code);
            }
        } else {
            res.writeHead(200, { 'Content-Type': contentType });
            res.end(data);
        }
    });
});

server.listen(PORT, () => {
    console.log('NeuraLens Server running at http://localhost:' + PORT);
    console.log('Press Ctrl+C to stop the server');
});

// Handle graceful shutdown
process.on('SIGINT', () => {
    console.log('\\nShutting down server...');
    server.close(() => {
        console.log('Server stopped.');
        process.exit(0);
    });
});
'''
    
    with open('server.js', 'w') as f:
        f.write(server_code)
    
    print("✅ Node.js server file created: server.js")
    return True

def create_package_json():
    """Create package.json for Node.js"""
    package_data = {
        "name": "neuralens",
        "version": "1.0.0",
        "description": "NeuraLens - Predictive Vision System",
        "main": "server.js",
        "scripts": {
            "start": "node server.js",
            "dev": "node server.js"
        },
        "dependencies": {},
        "keywords": ["ai", "health", "vision", "diagnostics"],
        "author": "NeuraLens Team",
        "license": "MIT"
    }
    
    with open('package.json', 'w') as f:
        json.dump(package_data, f, indent=2)
    
    print("✅ package.json created")

def main():
    print("NeuraLens - Node.js Alternative Setup")
    print("=" * 40)
    
    # Create Node.js server
    create_nodejs_server()
    create_package_json()
    
    print("\n🚀 To run NeuraLens with Node.js:")
    print("1. node server.js")
    print("2. Open http://localhost:5000")
    print("\n📝 Note: This is a simplified version for demonstration")
    print("   For full AI functionality, install Python and run app.py")

if __name__ == "__main__":
    main()

