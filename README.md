# My AWS Cloud Resume Challenge ☁️

Hi, I'm **Arianna Hernandez**! I'm a Service Desk Analyst II who's exploring where cloud technologies could take my IT career.

This website started as a way to learn AWS beyond videos and tutorials. I wanted to see how the pieces actually fit together: how a website gets delivered, how an API works, and how infrastructure can be managed with code. I'm still a beginner, and I've relied on step-by-step guidance from Copilot throughout the process. But I've also spent a lot of time setting things up, testing, troubleshooting errors, and learning what each service does.

**[Visit my live resume](https://dwyybxphfh3xl.cloudfront.net)** · **[Connect on LinkedIn](https://www.linkedin.com/in/ariannahernandezks)**

## So, what did I build?

A personal resume website hosted on AWS, with a visitor counter that updates when someone visits the page.

Here's how it works:

- **Amazon S3** stores the website files: HTML, CSS, JavaScript, and my photo.
- **Amazon CloudFront** delivers the site over HTTPS while keeping the S3 bucket private through Origin Access Control (OAC).
- **Amazon API Gateway** gives the website a URL to request the visitor count.
- **AWS Lambda**, running Python, handles the counter request.
- **Amazon DynamoDB** stores the count.
- **Terraform** defines and manages the AWS infrastructure in my test environment.

When the page loads, JavaScript calls the API, Lambda works with DynamoDB, and the website displays the returned count. It's a small feature, but getting all those services to work together taught me a lot!

## What I used

| Area | Tools and services |
| --- | --- |
| Website | HTML, CSS, JavaScript |
| Hosting | Amazon S3, CloudFront |
| Backend | API Gateway, AWS Lambda (Python 3.13), DynamoDB |
| Security | AWS IAM, CloudFront OAC |
| Infrastructure | Terraform |
| Workflow | AWS CLI, PowerShell, Git, GitHub |

## What's in this repository?

- **`website/`** contains the resume website and its assets.
- **`terraform/`** contains the infrastructure configuration and the Lambda Python source file.
- **`.gitignore`** keeps local Terraform state, plans, and other generated files out of the public repository.

I keep my production resume separate from the Terraform test environment so I can practice without disrupting the original site.

## What I've learned so far

One of my biggest takeaways is that cloud services make much more sense when I can follow a request from beginning to end. I've learned how CloudFront connects to S3, how API Gateway invokes Lambda, and how Lambda uses DynamoDB.

Terraform has been a learning curve, too. I've practiced reading plans, fixing configuration errors, checking resource state, and understanding why it matters to deploy to the correct AWS account. I've also started using Git and GitHub to track my work instead of relying only on local copies.

I'm not presenting this as something I figured out completely on my own. **I built it with Copilot's guidance while learning the fundamentals**, and I'm continuing to develop the skills to understand, maintain, and improve it.

## A note about deployment

The Terraform configuration uses a local AWS CLI profile named `cloud-resume-test` and restricts the allowed AWS account. It's specific to my test environment, not a ready-to-run template for someone else's account.

The public repository doesn't include Terraform state, saved plans, or AWS credentials. Website updates are currently deployed manually to S3, followed by a CloudFront cache invalidation.

## What's next?

- [ ] Set up **GitHub Actions** to deploy website updates automatically, using AWS OIDC rather than stored access keys.
- [ ] Add automated checks and tests.
- [ ] Document the architecture and deployment steps in more detail.
- [ ] Explore a custom domain and certificate.
- [ ] Improve monitoring and cost visibility.

## More of my AWS learning

I've also completed guided hands-on labs through **NextWork**, covering VPC networking, IAM security, S3 website hosting, and AWS account setup. You can [explore those projects here](https://nextwork.ai/portfolio/eager_cyan_zesty_kea?s=2puz7nuk).

Thanks for stopping by! I'm excited to keep learning, building, and finding my path in cloud technology.
