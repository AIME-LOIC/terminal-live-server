# HTML Runner

A lightweight Python-based development server that allows you to serve any HTML file from any directory directly from the terminal. This project eliminates the need for browser extensions such as Live Server while providing a simple and flexible way to preview web projects.

---

## Overview

HTML Runner is designed for developers who need a quick way to launch static web projects. Simply provide the path to an HTML file and choose a port number. The application will automatically start a local web server and open the file in your default browser.

The server works with:

* HTML files
* CSS files
* JavaScript files
* Images
* Fonts
* Other static assets

Because the server runs from the target file's directory, all relative paths continue to work correctly.

---

## Features

* Serve HTML files from any location
* Automatic browser launch
* User-defined port selection
* Supports complete static websites
* No external dependencies
* Cross-platform support
* Lightweight and fast
* Terminal-based workflow

---

## Requirements

* Python 3.8 or newer

Verify installation:

```bash
python3 --version
```

Example output:

```text
Python 3.12.0
```

---

## Project Structure

```text
html-runner/
│
├── server.py
├── README.md
│
└── example/
    ├── index.html
    ├── style.css
    └── script.js
```

---

## Installation

Clone the repository:

```bash
git clone https://github.com/AIME-LOIC/terminal-live-server.git
```

Navigate to the project directory:

```bash
cd terminal-live-server
```

No additional packages are required.

---



## Running the Application

Start the server:

```bash
python3 server.py
```

You will be prompted to enter:

```text
HTML file path:
```

Example:

```text
/home/user/projects/portfolio/index.html
```

Next:

```text
Port:
```

Example:

```text
8080
```

The server will start:

```text
Serving: /home/user/projects/portfolio/index.html
URL: http://localhost:8080/index.html
```

Your browser should automatically open the page.

---

## Example Usage

Suppose you have the following website:

```text
portfolio/
├── index.html
├── about.html
├── css/
│   └── style.css
├── js/
│   └── app.js
└── images/
    └── logo.png
```

Run:

```bash
python3 server.py
```

Input:

```text
HTML file path:
/home/user/portfolio/index.html

Port:
8080
```

Open:

```text
http://localhost:8080/index.html
```

All linked files will load normally.

---

## How It Works

1. User selects an HTML file.
2. The script verifies that the file exists.
3. The directory containing the file becomes the server root.
4. A local HTTP server is launched.
5. The browser automatically opens the selected page.
6. Static assets are served from the same directory structure.

---

## Stopping the Server

To stop the server, press:

```text
CTRL + C
```

The application will terminate immediately.

---

## Common Development Ports

| Port | Description          |
| ---- | -------------------- |
| 3000 | Frontend development |
| 5000 | General development  |
| 8000 | Python default       |
| 8080 | Alternative HTTP     |
| 9000 | Testing              |

---

## Troubleshooting

### Port Already In Use

Error:

```text
OSError: [Errno 98] Address already in use
```

Solution:

Choose another port:

```text
3000
5000
8080
9000
```

---

### File Not Found

Error:

```text
File not found!
```

Solution:

Verify that the path is correct and that the file exists.

Example:

```text
/home/user/project/index.html
```

---

### Browser Does Not Open

The server will still run normally.

Open the displayed URL manually:

```text
http://localhost:8080/index.html
```

---

## Future Improvements

Potential enhancements:

* Directory picker
* HTTPS support
* Auto-reload on file changes
* Custom host configuration
* Multiple file tabs
* Theme support
* GUI interface
* Docker integration

---

## License

MIT License

You are free to use, modify, distribute, and integrate this project into personal or commercial applications.

---

## Author

Aime Loic

Backend Developer, Student, and Technology Enthusiast.

