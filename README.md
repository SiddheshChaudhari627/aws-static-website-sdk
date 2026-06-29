# 🚀 Automate Static Website Hosting using AWS SDK (boto3)

## 📌 Project Overview

This project automates the deployment of a static website on Amazon S3 using Python and the AWS SDK (boto3). Instead of manually creating an S3 bucket and uploading files through the AWS Console, the Python script performs these tasks automatically.

The project demonstrates Infrastructure Automation using AWS SDK and is suitable for beginners learning AWS Cloud and Python automation.

---

## 🛠 Technologies Used

- Python 3
- AWS SDK for Python (boto3)
- Amazon S3
- AWS IAM
- Git
- GitHub

---

## 📂 Project Structure

```
aws-static-website-sdk/
│
├── website/
│   ├── index.html
│   └── style.css
│
├── Screenshots/
│
├── upload.py
├── requirements.txt
├── .gitignore
└── README.md
```

---

## ⚙️ Features

✅ Automatically creates an S3 bucket

✅ Uploads website files using boto3

✅ Sets correct Content-Type for HTML and CSS files

✅ Ready for Static Website Hosting

✅ Beginner-friendly project

---

## 🚀 How to Run

### 1. Clone the repository

```bash
git clone https://github.com/SiddheshChaudhari627/aws-static-website-sdk.git
```

---

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

---

### 3. Configure AWS CLI

```bash
aws configure
```

Provide:

- AWS Access Key
- AWS Secret Access Key
- Region
- Output Format

---

### 4. Run the script

```bash
python upload.py
```

The script will:

- Create an S3 bucket
- Upload website files
- Display the bucket name

---

## 🌐 Website

After enabling Static Website Hosting on the bucket, the website can be accessed using the Amazon S3 Website Endpoint.

---

## 📸 Screenshots

### Project Structure

(Add screenshot)

---

### Python Script Execution

(Add screenshot)

---

### Amazon S3 Bucket

(Add screenshot)

---

### Static Website

(Add screenshot)

---

## 📚 Learning Outcomes

Through this project I learned:

- AWS SDK (boto3)
- Amazon S3 Automation
- Bucket Creation using Python
- Uploading files programmatically
- Git and GitHub workflow
- Infrastructure Automation

---

## 🔮 Future Improvements

- Enable Static Website Hosting automatically
- Configure Bucket Policy automatically
- Upload images and JavaScript files
- Generate Website URL automatically
- Add logging and error handling
- Deploy using GitHub Actions

---

## 👨‍💻 Author

**Siddhesh Chaudhari**

GitHub: https://github.com/SiddheshChaudhari627

---