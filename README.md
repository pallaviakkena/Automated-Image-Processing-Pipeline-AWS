# Automated Image Processing Pipeline using AWS

This project demonstrates a **serverless image processing workflow** using **AWS Lambda**, **S3**, **SNS**, **SQS**, and **CloudWatch**.

Whenever a new image is uploaded to the input S3 bucket:
1. Lambda is triggered automatically.
2. The image is copied to the output bucket.
3. Notifications are sent using SNS.
4. A message is pushed to SQS.
5. Logs are stored in CloudWatch.

---

##  AWS Services Used
- **S3** – Stores input and processed images
- **Lambda** – Runs Python code to process images
- **SNS** – Sends email alerts on success or failure
- **SQS** – Queues processing messages
- **CloudWatch** – Monitors and logs Lambda activity
- **EC2** – Optional instance for manual image uploads or monitoring

---

## Folder Structure
AWS-Image-Pipeline/
├── lambda_function/
│ └── lambda_function.py
├── sample-input/
├── sample-output/
└── README.md


---

## How It Works
1. Upload an image to `image-input-pallavi/raw-images/`.
2. Lambda triggers automatically.
3. Processed image appears in `image-output-pallavi/processed-images/`.
4. SNS sends an email alert.
5. Logs are visible in CloudWatch.

---

## Future Enhancements
- Image resizing or watermarking with Pillow library
- Store metadata in DynamoDB
- Add a web dashboard for uploads

---

## Author
**Pallavi Akkena**  
Project: *Automated Image Processing Pipeline using AWS*  












