# Python + AWS Automation

[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![AWS](https://img.shields.io/badge/AWS-S3%20%7C%20EC2%20%7C%20Bedrock-232F3E?logo=amazon-aws&logoColor=white)](https://aws.amazon.com/)
[![Boto3](https://img.shields.io/badge/Boto3-AWS%20SDK-FF9900?logo=amazon-aws&logoColor=white)](https://boto3.amazonaws.com/v1/documentation/api/latest/index.html)

A hands-on project that teaches Python fundamentals and AWS cloud automation. It includes daily Jupyter notebooks and a **capstone S3 backup system** built with Python and Boto3.

**Author:** [Jonjicjan](https://github.com/jonjicjan/Python-AWS-Automation)

---

## Table of contents

- [Overview](#overview)
- [Features](#features)
- [Tech stack](#tech-stack)
- [How it works](#how-it-works)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Configuration](#configuration)
- [Usage](#usage)
- [Testing the project](#testing-the-project)
- [10-day learning path](#10-day-learning-path)
- [Project structure](#project-structure)
- [Troubleshooting](#troubleshooting)
- [Resume and LinkedIn](#resume-and-linkedin)
- [License](#license)

---

## Overview

This repository documents a structured learning journey from basic Python to real AWS automation.

| Phase | What you learn | Where |
|-------|----------------|-------|
| **Days 1–5** | Python basics, functions, file handling, OOP | Jupyter notebooks |
| **Days 6–9** | AWS with Boto3 — EC2, S3, Bedrock | Jupyter notebooks |
| **Day 10** | Full backup automation project | `Project4/` |

The **capstone project** is a command-line backup tool that uploads files to Amazon S3, restores them when needed, and cleans up old backups automatically.

---

## Features

### Capstone — AWS S3 Cloud Backup System

| Feature | Description |
|---------|-------------|
| **Backup** | Upload local files to S3 in a timestamped folder |
| **Restore** | Download a selected backup back to your machine |
| **List** | View all existing backups in the bucket |
| **Delete** | Remove a specific backup folder |
| **Retention** | Keep the latest N backups and delete older ones |
| **CLI + Menu** | Run via commands or an interactive menu |

---

## Tech stack

| Technology | Purpose |
|------------|---------|
| **Python 3.10+** | Core programming language |
| **Boto3** | AWS SDK for Python |
| **Amazon S3** | Cloud file storage |
| **Amazon EC2** | Virtual server automation (Day 6) |
| **Amazon Bedrock** | Generative AI (Day 9) |
| **Jupyter Notebook** | Interactive learning |
| **python-dotenv** | Environment variable management |

---

## How it works

```
┌─────────────────┐      upload       ┌──────────────────┐
│  Local backup/  │  ──────────────►  │   Amazon S3      │
│  folder         │                   │   Bucket         │
└─────────────────┘                   └──────────────────┘
                                              │
                    list / restore / delete   │
                                              ▼
                                      ┌──────────────────┐
                                      │  Local restore/  │
                                      │  folder          │
                                      └──────────────────┘
```

1. You place files in `Project4/backup/`.
2. The tool uploads them to S3 under a folder like `Backup_2026-07-24_22-30-00`.
3. You can list, restore, delete, or run retention cleanup at any time.

---

## Prerequisites

Before running the capstone project, make sure you have:

1. **Python 3.10 or higher** installed
2. An **AWS account** ([aws.amazon.com](https://aws.amazon.com))
3. **AWS credentials** (Access Key ID + Secret Access Key)
4. An **S3 bucket** created in your AWS account
5. IAM permissions for S3:
   - `s3:ListBucket`
   - `s3:PutObject`
   - `s3:GetObject`
   - `s3:DeleteObject`

> **Security note:** Never commit your `.env` file or AWS credentials to GitHub.

---

## Installation

Follow these steps in order.

### Step 1 — Clone the repository

```powershell
git clone https://github.com/JibbranAli/Python-With_AWS-10-Days.git
cd Python-With_AWS-10-Days
```

### Step 2 — Create a virtual environment

**Windows (PowerShell):**

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**macOS / Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### Step 3 — Install dependencies

```powershell
pip install -r requirements.txt
```

### Step 4 — Set up AWS credentials

**Option A — AWS CLI (recommended)**

Install the [AWS CLI](https://aws.amazon.com/cli/), then run:

```powershell
aws configure
```

Enter your Access Key, Secret Key, and region (e.g. `ap-south-1`).

**Option B — Credentials file (without CLI)**

Create `C:\Users\<YourName>\.aws\credentials`:

```ini
[default]
aws_access_key_id = YOUR_ACCESS_KEY
aws_secret_access_key = YOUR_SECRET_KEY
```

Create `C:\Users\<YourName>\.aws\config`:

```ini
[default]
region = ap-south-1
```

---

## Configuration

### Step 1 — Create your `.env` file

**Windows:**

```powershell
copy .env.example .env
```

**macOS / Linux:**

```bash
cp .env.example .env
```

### Step 2 — Edit `.env` with your values

```env
AWS_S3_BUCKET=your-bucket-name-here
AWS_REGION=ap-south-1
LOCAL_BACKUP_FOLDER=backup
LOCAL_RESTORE_FOLDER=restore
BACKUP_RETENTION_COUNT=3
```

| Variable | Description |
|----------|-------------|
| `AWS_S3_BUCKET` | Name of your S3 bucket (required) |
| `AWS_REGION` | AWS region where the bucket lives |
| `LOCAL_BACKUP_FOLDER` | Local folder to upload from |
| `LOCAL_RESTORE_FOLDER` | Local folder where restored files are saved |
| `BACKUP_RETENTION_COUNT` | Number of recent backups to keep during cleanup |

### Step 3 — Add files to back up

Place any files you want to upload inside:

```
Project4/backup/
```

A sample file `notes.txt` is already included.

---

## Usage

Go to the capstone folder first:

```powershell
cd Project4
```

### Interactive menu

```powershell
python main.py
```

You will see:

```
========================================
AWS S3 Cloud Backup System
========================================
1. Backup files
2. Restore files
3. List backups
4. Delete backup
5. Apply retention policy
6. Exit
```

### Command-line interface

| Command | What it does |
|---------|--------------|
| `python main.py backup` | Upload files from `backup/` to S3 |
| `python main.py list` | Show all backup folders |
| `python main.py restore --folder <name>` | Restore a specific backup |
| `python main.py delete --folder <name>` | Delete a specific backup |
| `python main.py cleanup` | Remove old backups, keep latest 3 |
| `python main.py --help` | Show all available commands |

**Examples:**

```powershell
python main.py backup
python main.py list
python main.py restore --folder Backup_2026-07-24_22-15-30
python main.py delete --folder Backup_2026-07-24_22-15-30
python main.py cleanup
```

---

## Testing the project

Use this checklist to verify everything works end to end.

### Test 1 — Backup

```powershell
cd Project4
echo "Hello AWS" > backup\test-file.txt
python main.py backup
```

**Expected result:** Files upload successfully and you see a message like `Backup completed: Backup_2026-07-24_...`

### Test 2 — List backups

```powershell
python main.py list
```

**Expected result:** Your backup folder name appears in the list.

### Test 3 — Restore

```powershell
python main.py restore --folder Backup_2026-07-24_22-15-30
```

Replace the folder name with the one from Test 2.

**Expected result:** Files appear in `Project4/restore/`.

### Test 4 — Verify in AWS Console

1. Open [AWS S3 Console](https://s3.console.aws.amazon.com/)
2. Open your bucket
3. Confirm backup folders and uploaded files are visible

### Test 5 — Retention cleanup (optional)

Run `python main.py backup` four or more times, then:

```powershell
python main.py cleanup
```

**Expected result:** Only the latest 3 backups remain.

---

## 10-day learning path

| Day | File | Topics covered |
|-----|------|----------------|
| 1 | `Day 1 .ipynb` | Variables, data types, strings |
| 2 | `Day2.ipynb` | If/else, conditional logic |
| 3 | `day3.ipynb` | Functions, loops, collections |
| 4 | `Day4.ipynb` | File reading and writing |
| 5 | `Day5.ipynb` | Classes, inheritance, OOP |
| 6 | `Day6.ipynb` | Boto3, EC2 instance launch |
| 7 | `Day7.ipynb` | S3 buckets, upload, download |
| 9 | `day9.ipynb` | Amazon Bedrock, generative AI |
| 10 | `Project4/` | Capstone — S3 backup system |

### Running notebooks

Open any `.ipynb` file in **VS Code**, **Cursor**, or **Jupyter Notebook** and run the cells.

```powershell
pip install notebook
jupyter notebook
```

> **Note:** Days 6, 7, 9, and Project4 require valid AWS credentials. EC2 and Bedrock may incur AWS charges.

---

## Project structure

```
Python-With_AWS-10-Days/
│
├── Project4/                     # Capstone backup system
│   ├── main.py                   # Entry point (CLI + menu)
│   ├── config.py                 # Reads settings from .env
│   ├── s3_service.py             # Shared S3 helper functions
│   ├── backup.py                 # Upload logic
│   ├── restore.py                # Download logic
│   ├── list_backup.py            # List all backups
│   ├── delete_backup_folder.py   # Delete one backup
│   ├── delete_3_backup.py        # Retention cleanup
│   ├── backup/                   # Files to upload (input)
│   └── restore/                  # Restored files (output)
│
├── Day 1 .ipynb                  # Learning notebooks
├── Day2.ipynb
├── day3.ipynb
├── Day4.ipynb
├── Day5.ipynb
├── Day6.ipynb
├── Day7.ipynb
├── day9.ipynb
│
├── requirements.txt              # Python dependencies
├── .env.example                  # Environment template
├── .gitignore
└── README.md
```

---

## Troubleshooting

| Problem | Likely cause | Solution |
|---------|--------------|----------|
| `No module named 'boto3'` | Dependencies not installed | Activate venv, run `pip install -r requirements.txt` |
| `Unable to locate credentials` | AWS not configured | Run `aws configure` or create `~/.aws/credentials` |
| `Access Denied` | Missing IAM permissions | Add S3 permissions to your IAM user |
| `NoSuchBucket` | Wrong bucket name | Check `AWS_S3_BUCKET` in `.env` |
| `No files found in backup` | Empty backup folder | Add files to `Project4/backup/` |
| `No objects found for backup` | Wrong folder name | Run `python main.py list` and copy the exact name |

---

## Resume and LinkedIn

### Resume — project title

**AWS S3 Cloud Backup System (Python Automation)**

### Resume — bullet points

- Built a Python backup automation tool using **Boto3** to upload, restore, list, and delete files in **Amazon S3**
- Implemented an automated **retention policy** to manage old backups and control storage usage
- Designed a modular codebase with shared S3 service layer, environment-based config, and CLI support
- Completed a 10-day AWS learning track covering **Python**, **EC2**, **S3**, and **Amazon Bedrock**

### Skills to highlight

`Python` · `AWS` · `Amazon S3` · `EC2` · `Boto3` · `Cloud Automation` · `CLI Development` · `Jupyter`

### LinkedIn post template

> Completed my **Python + AWS Automation** project!
>
> Built an **S3 Cloud Backup System** with Python and Boto3 that backs up files to the cloud, restores them on demand, and applies an automated retention policy.
>
> Also worked with **EC2** and **Amazon Bedrock** through hands-on notebooks.
>
> GitHub: https://github.com/JibbranAli/Python-With_AWS-10-Days
>
> #Python #AWS #CloudComputing #Boto3 #Automation

---

## License

This project is for learning and portfolio use. You are welcome to fork and extend it.

---

## Links

- **GitHub:** [github.com/jonjicjan/Python-AWS-Automation](https://github.com/jonjicjan/Python-AWS-Automation)
- **AWS S3 Docs:** [docs.aws.amazon.com/s3](https://docs.aws.amazon.com/s3/)
- **Boto3 Docs:** [boto3.amazonaws.com](https://boto3.amazonaws.com/v1/documentation/api/latest/index.html)
