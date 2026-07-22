# Ready Ride Rentals — Google Cloud + HQ Rental Software

## Included
- Branded responsive homepage
- Secure five-step booking interface
- Google App Engine Python backend
- Server-side HQ API proxy so credentials are never exposed in the browser
- Preview mode when HQ credentials are absent
- Exact Ready Ride email, domain, Facebook and Instagram links

## HQ activation
1. In HQ as an administrator, enable **Settings > Car Rental > Integrations > Custom Integration**.
2. HQ will provide the base API URL, encoded token, and Postman collection.
3. Set `HQ_BASE_URL`, `HQ_AUTH_TOKEN`, `HQ_BRAND_ID`, and `HQ_PAYMENT_METHOD_ID` as secure environment values.
4. Confirm the actual location IDs, customer fields, vehicle-class response fields, payment gateway, security deposit, rates, taxes, mileage and additional charges in the HQ tenant.

## Google deployment
```bash
gcloud auth login
gcloud config set project YOUR_PROJECT_ID
gcloud app create --region=us-east1
gcloud app deploy
```
Then map `readyriderentalscfla.com` in App Engine > Settings > Custom domains and update DNS at the domain registrar.

## Security
Never place HQ tokens in HTML or JavaScript. For production, store secrets in Google Secret Manager or protected runtime environment settings.

## Final testing checklist
- Test availability and timezone behavior
- Test customer creation and required custom fields
- Test reservation confirmation
- Test payment link using gateway test mode
- Test confirmation emails
- Test cancellation and refund policy display
- Verify mobile experience
