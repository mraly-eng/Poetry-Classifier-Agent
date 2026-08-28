# Vercel Web Analytics Setup

This project has been configured to use Vercel Web Analytics.

## Configuration Details

### Files Modified/Created:
1. **public/vercel-analytics.js** - Custom JavaScript file that injects the Vercel Analytics script
2. **.chainlit/config.toml** - Updated to reference the custom JS file via `custom_js` parameter

### How It Works:
- Chainlit loads the custom JavaScript file from the `public` directory
- The script automatically injects the Vercel Analytics tracking code from Vercel's CDN
- Analytics data is collected and sent to your Vercel dashboard

## Enabling Analytics in Vercel Dashboard

**IMPORTANT**: To activate analytics data collection, you must enable it in your Vercel project:

1. Log in to your [Vercel Dashboard](https://vercel.com/dashboard)
2. Select your project
3. Click on the **Analytics** tab in the sidebar
4. Click the **Enable** button
5. Deploy your application to Vercel

Once enabled, Vercel will add the necessary routes (`/_vercel/insights/*`) to your deployment.

## Verification

After deploying to Vercel:
1. Open your application in a browser
2. Open Browser Developer Tools (F12)
3. Go to the Network tab
4. Look for requests to `/_vercel/insights/` endpoints
5. Check your Vercel dashboard Analytics section for data (may take a few hours to appear)

## Local Development

Analytics tracking is automatically included when running the application locally. However, data will only be sent when deployed to Vercel with Analytics enabled in your project settings.

## Additional Configuration

If you need to customize the analytics behavior (e.g., filter certain events), you can modify the `public/vercel-analytics.js` file. See the [Vercel Analytics documentation](https://vercel.com/docs/analytics/package) for advanced configuration options.
