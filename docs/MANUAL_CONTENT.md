# BLOOMORA USER MANUAL

## 1. Introduction
Bloomora is a web-based digital bouquet studio. It allows users to create a custom digital bouquet and greeting card, export the result as PNG, and save creations to Amazon S3. Bloom Studio also provides an aesthetic interface for viewing and controlling the configured Amazon EC2 instance.

## 2. Starting Bloomora
Open the project folder, activate the Python virtual environment, install `requirements.txt`, configure `.env`, and run `python app.py`. Open the local Flask address shown in the terminal.

## 3. Home
The Home page introduces Bloomora. Select **Create a Bouquet** to enter the editor. Recent Blooms displays the latest creations obtained from the `creations/` prefix in Amazon S3.

## 4. Creating a Bouquet
The editor has three main areas. The left panel contains assets, the center contains the bouquet canvas, and the right panel contains selected-element controls and the greeting card form.

### Adding an asset
Choose Flowers, Wrapper, Ribbon, Decor, or Background. Click an asset card. Visual assets are added to the bouquet canvas. Background choices change the canvas background.

### Moving an element
Click and drag an element inside the canvas. Release the mouse when the element reaches the intended position.

### Selecting an element
Click an element. A dashed blue selection indicator appears and the element name is shown in the control panel.

### Resizing
Use **− Size** to reduce the selected element and **+ Size** to enlarge it.

### Rotating
Use **Rotate Left** or **Rotate Right** to rotate the selected element in 15-degree increments.

### Layer management
Use **Forward** to move the selected visual above other elements. Use **Backward** to move it one layer backward.

### Deleting
Select an element and click **Delete Element**.

## 5. Greeting Card
Fill in Recipient Name, Message, and Sender Name. The greeting card preview updates immediately on the bouquet canvas.

## 6. Downloading PNG
Enter a bouquet name and click **Download PNG**. Bloomora uses html2canvas to render the bouquet canvas and downloads the generated PNG to the browser.

## 7. Saving to Amazon S3
Click **Save My Bloom**. Bloomora renders the canvas, converts it into a PNG Blob, sends it to Flask using FormData, validates the PNG, creates a secure filename, and uploads it with boto3 to the `creations/` prefix in the configured S3 bucket. After success, Bloomora opens Cloud Gallery.

## 8. Cloud Gallery
Cloud Gallery reads creation objects from Amazon S3. Each card shows a preview, object-derived filename, modified date, and file size. Use View, Download, or Delete. Deletion requires confirmation.

## 9. Cloud Assets
Cloud Assets demonstrates S3 management. The status cards show connection state, active bucket, total objects, and total listed storage size. The table shows object name, object key, size, and last modified time.

To upload an asset, choose a category, select a supported image/SVG file, and click **Upload to S3**. Bloomora uploads it to the category prefix under `assets/`. Download and delete actions operate on the selected S3 object.

## 10. Cloud Studio
Cloud Studio reads the configured EC2 instance using boto3. Its friendly state messages are:
- running: Bloom Studio is Online
- stopped: Bloom Studio is Sleeping
- pending: Bloom Studio is Waking Up
- stopping: Bloom Studio is Going to Sleep

Use Start Studio to start a stopped instance. Use Stop Studio to stop a running instance. Use Restart to reboot a running instance. Stop and restart require confirmation. Refresh reloads current EC2 information.

Expand **Technical Cloud Details** to display Instance Name, Instance ID, Instance Type, Instance State, Public IP, Private IP, Availability Zone, and AWS Region.

## 11. Cloud Error States
If credentials, network, bucket, IAM permission, or EC2 configuration is unavailable, Bloomora displays a friendly cloud error state instead of a Python traceback. Check `.env`, internet access, IAM policy, region, bucket name, and instance ID.

## 12. Security Notes
AWS credentials are read from `.env` and are not hardcoded. Upload filenames use `secure_filename`. Upload size is limited to 10 MB. Asset categories and file extensions are validated. Destructive actions require confirmation. Never include `.env` in a public repository or report screenshot.

## 13. Closing
Bloomora combines an interactive web editor with real cloud management through Amazon S3 and Amazon EC2. The interface intentionally uses a soft pastel visual language rather than imitating the AWS Management Console.
