# BLOOMORA
**Create a little bloom for someone special.**

Bloomora is a functional Flask web application for creating digital bouquets. The interactive editor supports adding, dragging, resizing, rotating, layering and deleting starter SVG assets. Greeting text updates in real time. html2canvas exports the 700-style square canvas to PNG, and Flask uploads the result to Amazon S3 through boto3.

## Cloud architecture
User → Bloomora Web → Flask Backend → boto3 → Amazon S3 / Amazon EC2

Amazon S3 stores cloud assets and bouquet creations. Amazon EC2 is exposed as Bloom Studio, with real start, stop, reboot and status actions.

## Install on Windows
1. Install Python 3.11+ and VS Code.
2. Open the `bloomora` folder in VS Code.
3. Create a virtual environment:
   `python -m venv venv`
4. Activate it:
   `venv\Scripts\activate`
5. Install dependencies:
   `pip install -r requirements.txt`
6. Copy `.env.example` to `.env`.
7. Fill your AWS configuration.
8. Run:
   `python app.py`
9. Open `http://127.0.0.1:5000`

The website still opens when AWS is not configured. Cloud pages show a graceful disconnected state.

## S3 setup
Create one S3 bucket in the same region configured in `.env`. Put its exact name in `S3_BUCKET_NAME`. Bloomora uses:
- `assets/flowers/`
- `assets/wrappers/`
- `assets/ribbons/`
- `assets/decorations/`
- `assets/backgrounds/`
- `creations/`

Local starter SVGs are bundled so the editor can be demonstrated immediately. The Cloud Assets page demonstrates S3 asset management.

## EC2 setup
Create an EC2 instance in your selected AWS region. Copy its Instance ID into `EC2_INSTANCE_ID`. The instance may be a small lab/demo instance. Bloomora reads real instance metadata and calls boto3 for start, stop and reboot.

## Minimal IAM policy
Replace `YOUR_BUCKET_NAME`, `REGION`, `ACCOUNT_ID`, and `INSTANCE_ID`.

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "BloomoraS3Bucket",
      "Effect": "Allow",
      "Action": ["s3:ListBucket"],
      "Resource": "arn:aws:s3:::YOUR_BUCKET_NAME"
    },
    {
      "Sid": "BloomoraS3Objects",
      "Effect": "Allow",
      "Action": ["s3:GetObject", "s3:PutObject", "s3:DeleteObject"],
      "Resource": "arn:aws:s3:::YOUR_BUCKET_NAME/*"
    },
    {
      "Sid": "BloomoraEC2Read",
      "Effect": "Allow",
      "Action": ["ec2:DescribeInstances"],
      "Resource": "*"
    },
    {
      "Sid": "BloomoraEC2Control",
      "Effect": "Allow",
      "Action": ["ec2:StartInstances", "ec2:StopInstances", "ec2:RebootInstances"],
      "Resource": "arn:aws:ec2:REGION:ACCOUNT_ID:instance/INSTANCE_ID"
    }
  ]
}
```

## Safe access key setup
Use an IAM user intended for this student project, attach only the minimal policy above, create an access key for local application use, and place the values only in `.env`. Never commit `.env` or show the secret key in screenshots.

## Demo flow
1. Open Home and explain the concept.
2. Open Create Bouquet.
3. Add flowers, wrapper, ribbon and decorations.
4. Drag, resize, rotate and change layers.
5. Edit the greeting card.
6. Download PNG.
7. Click Save My Bloom and show the S3-backed Cloud Gallery.
8. Open Cloud Assets and upload/delete an asset while explaining object keys and prefixes.
9. Open Cloud Studio, expand Technical Cloud Details and show real EC2 metadata.
10. Demonstrate Start/Stop/Reboot only when safe for the lab instance.

## Screenshot checklist
- Home hero and How Bloomora Works.
- Editor with several bouquet elements.
- Selected element indicator and element controls.
- Real-time greeting card.
- Exported PNG.
- Save success / Cloud Gallery.
- S3 creation object in Cloud Gallery.
- Cloud Assets connection cards and object table.
- Upload Asset form.
- S3 object key, size and last modified.
- Bloom Studio status.
- Technical Cloud Details.
- EC2 confirmation dialog.
- AWS S3 console bucket/object proof for the report.
- AWS EC2 console instance proof for the report.

See `docs/MANUAL_CONTENT.md` for the user manual draft.

## Docker mode
Bloomora dapat dijalankan dengan Docker. Docker mengemas runtime Flask, sedangkan Amazon S3 dan Amazon EC2 tetap layanan AWS eksternal yang diakses melalui boto3.

Quick start:
1. Copy `.env.example` menjadi `.env`.
2. Buka Docker Desktop.
3. Jalankan `docker compose up --build`.
4. Buka `http://127.0.0.1:5000`.
5. Cek `http://127.0.0.1:5000/health`.

Panduan lengkap tersedia di `docs/DOCKER_GUIDE.md`. Project juga mendukung `AWS_SESSION_TOKEN` untuk temporary AWS credentials.
