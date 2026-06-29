import boto3
import os
import uuid

# AWS Region
region = "ap-south-1"

# Create a unique bucket name
bucket_name = f"static-website-project-{uuid.uuid4().hex[:8]}"

# Create S3 client
s3 = boto3.client("s3", region_name=region)

try:
    # Create bucket
    s3.create_bucket(
        Bucket=bucket_name,
        CreateBucketConfiguration={
            "LocationConstraint": region
        }
    )

    print(f"✅ Bucket created: {bucket_name}")

    # Website folder
    folder = "website"

    # Upload files
    for file in os.listdir(folder):
        filepath = os.path.join(folder, file)

        if file.endswith(".html"):
            content_type = "text/html"
        elif file.endswith(".css"):
            content_type = "text/css"
        else:
            content_type = "binary/octet-stream"

        s3.upload_file(
            filepath,
            bucket_name,
            file,
            ExtraArgs={
                "ContentType": content_type
            }
        )

        print(f"✅ Uploaded: {file}")

    print("\n🎉 Website uploaded successfully!")
    print(f"Bucket Name : {bucket_name}")

except Exception as e:
    print("❌ Error:", e)