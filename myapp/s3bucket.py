import boto3
from django.conf import settings

s3 = boto3.client('s3')


def upload(file, key):
    try:
        s3.upload_fileobj(file, settings.shoutbucket, key)
        return True
    except Exception as e:
        print(e)
        return False


def generate_presigned_url(key):
    url = s3.generate_presigned_url('get_object',
                              Params={
                                  'Bucket': settings.shoutbucket,
                                  'Key': key
                              },
                              ExpiresIn=3600)
    return url