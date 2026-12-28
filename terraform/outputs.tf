output "api_gateway_url" {
  description = "Visitor counter API endpoint"
  value       = "${aws_apigatewayv2_api.visitor_api.api_endpoint}/visitor-count"
}