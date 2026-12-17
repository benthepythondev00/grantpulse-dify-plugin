# GrantPulse for Dify

GrantPulse gives Dify agents, Chatflows, and Workflows live access to open US federal and SLED grant opportunities from Grants.gov, enriched with historical agency award medians from USAspending.gov. The plugin calls the GrantPulse MCP endpoint at `https://grants.listingrail.com/mcp` and exposes five read-only tools.

The plugin is for grant writers, nonprofit development teams, research offices, and consultants who size or screen federal funding opportunities inside Dify.

## Setup

1. Install **GrantPulse** from the Dify Marketplace.
2. Add any of the five tools to an Agent, Chatflow, or Workflow.
3. Leave the API key field blank to use the free public tier, or paste an optional Solo or Team API key from `https://grants.listingrail.com/portal` for up to 50 rows per call and saved-search alerts on the GrantPulse website.

## Credentials

- **API key:** optional. The free public tier works with no key and returns up to 10 rows per call.
- An active Solo ($79/mo or $790/yr) or Team ($149/mo or $1,490/yr) API key from `https://grants.listingrail.com/portal` unlocks up to 50 rows per call.
- The key is sent only in the `X-API-Key` header to `grants.listingrail.com`. The plugin does not log or store it.

## Connection requirements

Outbound HTTPS access to `grants.listingrail.com` on port 443 is required. No other host is contacted by the plugin. Requests use a 30 second timeout.

## Tools

| Tool | What it does |
| --- | --- |
| `search_grants` | Search open federal grants by keyword, category, eligibility, agency, deadline window, minimum award, and sort order. |
| `get_grant_details` | Get the full record for one grant by Grants.gov opportunity number or GrantPulse grant ID, including synopsis, CFDA numbers, cost-sharing flag, and official link. |
| `list_agencies` | List active federal agencies with open grant counts and USAspending historical award medians. |
| `list_categories` | List funding categories and normalized applicant eligibility tags with live open grant counts. |
| `get_closing_soon_grants` | Return open grants closing within 1 to 90 days, filterable by eligibility or agency and sorted by soonest deadline. |

## Usage examples

- "Find open NIH grants eligible for a 501(c)(3) nonprofit closing in the next 45 days."
- "Look up opportunity PAR-25-079 and summarize its award ceiling, eligibility, and cost-sharing requirement."
- "Which federal agencies have the most open grants, and what is each agency's historical award median?"
- "Show education grants closing in the next 30 days and include the official Grants.gov link for each."

### In a workflow

1. Add a **Search Open Federal Grants** node and map a query or eligibility value from your workflow.
2. Pass the node's `json` output to a Code or LLM node. Each grant includes `opp_number`, `title`, `agency_name`, `close_date`, `award_ceiling_usd`, `usaspending_agency_median_usd`, and `official_url`.
3. Use **Get Grant Details** with an `opp_number` from the search result when you need the full synopsis and CFDA numbers.

## Data sources

Grant opportunities are synced daily from the public Grants.gov API. Historical agency award medians are synced from the public USAspending.gov API.

This product uses the Grants.gov API but is not endorsed or certified by the U.S. Department of Health and Human Services.

## Limitations

- The free public tier returns at most 10 rows per call.
- Award ceilings can be empty when Grants.gov does not publish one; the agency historical median is provided as a separate benchmark.
- The plugin covers US federal grant opportunities and does not provide individual financial aid or foundation grant records.
- Data reflects the latest daily GrantPulse sync and may lag Grants.gov by up to one day.

## Links

- Website: https://grants.listingrail.com/
- API and MCP documentation: https://grants.listingrail.com/mcp/
- Privacy policy: https://grants.listingrail.com/privacy
- Source repository: https://github.com/benthepythondev00/grantpulse-dify-plugin
- Contact: support@grantpulse.io
