import boto3
import json

s3 = boto3.client('s3')
sns = boto3.client('sns')
sqs = boto3.client('sqs')

# Replace with your SNS and SQS ARNs
TOPIC_ARN = 'arn:aws:sns:ap-south-1:293626296384:image-processing-alerts'
QUEUE_URL = 'https://sqs.ap-south-1.amazonaws.com/293626296384/image-processing-queue'

def lambda_handler(event, context):
    print("Event received:", json.dumps(event))

    source_bucket = event['Records'][0]['s3']['bucket']['name']
    source_key = event['Records'][0]['s3']['object']['key']
    destination_bucket = 'image-output-pallavi'
    destination_key = source_key.replace('raw-images/', 'processed-images/')

    try:
        # Copy file to output bucket
        s3.copy_object(
            CopySource={'Bucket': source_bucket, 'Key': source_key},
            Bucket=destination_bucket,
            Key=destination_key
        )

        # Send message to SQS
        sqs.send_message(
            QueueUrl=QUEUE_URL,
            MessageBody=json.dumps({
                'source': source_bucket,
                'destination': destination_bucket,
                'file': destination_key,
                'status': 'Processed'
            })
        )

        # Send success SNS alert
        message = f"✅ File processed and queued: {destination_key}"
        sns.publish(TopicArn=TOPIC_ARN, Message=message, Subject='Image Processing Success')

        print(message)
        return {'statusCode': 200, 'body': json.dumps(message)}

    except Exception as e:
        error_message = f"❌ Error processing {source_key}: {e}"
        sns.publish(TopicArn=TOPIC_ARN, Message=error_message, Subject='Image Processing Failed')
        print(error_message)
        return {'statusCode': 500, 'body': json.dumps(error_message)}
