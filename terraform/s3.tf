resource "aws_s3_bucket" "resume_website" {
  bucket_prefix = "cloud-resume-test-"

  tags = {
    Name        = "Cloud Resume Test Website"
    Environment = "Test"
    Project     = "Cloud Resume Challenge"
  }
}

resource "aws_s3_bucket_public_access_block" "resume_website" {
  bucket = aws_s3_bucket.resume_website.id

  block_public_acls       = true
  block_public_policy     = true
  ignore_public_acls      = true
  restrict_public_buckets = true
}

resource "aws_s3_bucket_versioning" "resume_website" {
  bucket = aws_s3_bucket.resume_website.id

  versioning_configuration {
    status = "Enabled"
  }
}

output "resume_bucket_name" {
  value = aws_s3_bucket.resume_website.bucket
}