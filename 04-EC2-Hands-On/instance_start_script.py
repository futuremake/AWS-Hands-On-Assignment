
# INSTANCE_ID=$"""(aws --endpoint-url=http://localhost:4566 ec2 run-instances \
#   --image-id ami-000000000001
#   --instance-type t3.micro
#   --key-name floci-key
#   --query 'Instances[0].InstanceId' --output text)"""
# echo "Launched: $INSTANCE_ID"
