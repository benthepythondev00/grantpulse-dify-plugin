# Privacy Policy for GrantPulse Dify Plugin

Last updated: 2026-12-17

This plugin is operated by Listingrail. It connects Dify to the GrantPulse API at `https://grants.listingrail.com/mcp`.

## Data the plugin sends

When a tool runs, the plugin sends the tool parameters you provide (search keywords, category, eligibility, agency, deadline window, award floor, sort order, row limit, or a grant or opportunity identifier) to `grants.listingrail.com` over HTTPS. If you configure an optional API key, the plugin sends it in the `X-API-Key` header to authenticate your GrantPulse account.

The plugin does not send your prompts, conversation history, Dify project data, or any other workspace content.

## Data the plugin receives

The API returns public US federal grant opportunity records, including opportunity number, title, agency, funding category, eligibility tags, award ceiling or floor, opening and closing dates, CFDA numbers, synopsis, and official Grants.gov link. It also returns USAspending historical agency award medians and agency level statistics.

## Storage and logging

The plugin does not collect, store, persist, or log tool inputs, API keys, or API responses on its runtime host. Requests are processed in memory and returned to Dify. Dify may retain tool inputs and outputs in your own workflow run logs according to your Dify configuration.

## Third parties

Requests go only to `grants.listingrail.com`, operated by Listingrail. Source grant records originate from the public Grants.gov API, and historical agency award medians originate from the public USAspending.gov API. The plugin does not share data with any other third party.

## Contact

Questions about this policy: support@grantpulse.io
