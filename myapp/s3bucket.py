import boto3
import mimetypes  # Import the mimetypes module
from django.conf import settings

s3 = boto3.client('s3')

def upload(file, key):
    try:
        # Guess the MIME type of the file based on its extension
        content_type, _ = mimetypes.guess_type(key)
        if content_type is None:
            content_type = 'application/octet-stream'  # Default MIME type
        
        s3.upload_fileobj(
            file,
            settings.AWS_STORAGE_BUCKET_NAME,
            key,
            ExtraArgs={
                'ContentType': content_type  # Set the ContentType for the uploaded file
            }
        )
        return True
    except Exception as e:
        print(e)
        return False

def generate_presigned_url(key):
    url = s3.generate_presigned_url('get_object',
                              Params={
                                  'Bucket': settings.AWS_STORAGE_BUCKET_NAME,
                                  'Key': key,
                                  'ResponseContentDisposition': 'inline',
                                  # Optionally, you could also specify the 'ResponseContentType' parameter here if needed
                              },
                              ExpiresIn=3600)
    return url