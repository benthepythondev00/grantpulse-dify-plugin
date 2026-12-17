# Listing research: GrantPulse (Dify Plugin Marketplace)

Date: 2026-12-17
Store: Dify Plugin Marketplace (langgenius/dify-plugins, marketplace.dify.ai)

## Search terms
- grants: rank before: not found of 85 (marketplace.dify.ai/search?q=grants)
- grant writing: rank before: not found of 77 (marketplace.dify.ai/search?q=grant%20writing)
- federal grants: rank before: not found of 5 (marketplace.dify.ai/search?q=federal%20grants)
- grantpulse: rank before: not found of 0 (marketplace.dify.ai/search?q=grantpulse)
- usaspending: rank before: not found of 1 (marketplace.dify.ai/search?q=usaspending)
- nonprofit: rank before: not found of 2 (marketplace.dify.ai/search?q=nonprofit)

Source: Dify Marketplace search pages opened 2026-12-17 for each term. No GrantPulse plugin exists on the store; GrantPulse and Listingrail each appear 0 times in plugin search.

## Rivals
- [Public Records](https://marketplace.dify.ai/plugin/publicrecords/publicrecords): "Run Public Records Apify Actors (jobs, tenders, grants, marketplace data, sports) with your own Apify API token."; free plugin listing, requires an Apify account and paid Actors; 26 installs; leads with a bring-your-own-token Apify runner.
- [OptimistFi](https://marketplace.dify.ai/plugin/optimistfi/optimistfi): "US company disclosures. Insider trades from SEC Form 4, House members' stock trades, 8-K events and red-flag checks from SEC EDGAR, and projected earnings dates. No API key."; free plugin, no API key; 54 installs; leads with keyless public-source financial data.
- [SpecStream](https://marketplace.dify.ai/plugin/specstream/specstream): "The live web data engine. One platform to build, search, extract, enrich, map, and monitor data across the entire web."; free plugin, pay per delivered result after approval; 66 installs; leads with an approval-gated paid data platform.
- [NeuralVerge](https://marketplace.dify.ai/plugin/neuralverge/neuralverge): "NeuralVerge is the data layer for agentic AI. Ask a question in plain language and get a structured, cited answer drawn from 300+ sources."; free plugin, connect over MCP or REST; 49 installs; leads with a broad multi-source data layer.
- [AutoScrape Building Permits](https://marketplace.dify.ai/plugin/avabuildsdata/autoscrape-building-permits): "Official-source building permit evidence for contractor leads, roof-age research, solar AHJ, and property workflows."; free plugin with a no-key public evaluation endpoint; 97 installs; leads with one official-source public-records lookup tool.
- [DataForB2B](https://marketplace.dify.ai/plugin/dataforb2b/dataforb2b): "Power your sales or recruiting AI agent with live B2B data."; free plugin, API key required; 127 installs; leads with 70+ people and company filters.

## Applied
- Title: GrantPulse
- Headline: Search live open US federal and SLED grants from Grants.gov with USAspending historical agency award medians, full grant details, agency and category lookups, and closing-soon deadline filters.
- Description: Five read-only tools over the fixed HTTPS MCP endpoint grants.listingrail.com/mcp. Free public tier works with no API key (up to 10 rows per call); an optional Solo or Team API key unlocks up to 50 rows per call.
- Why: The marketplace has no US federal grant discovery plugin (0 results for grantpulse, no grants-specific grant feed for grant writing, federal grants, or usaspending). The closest listings are a bring-your-own-token Apify runner (Public Records), a company-disclosure plugin (OptimistFi), broad data layers that do not index Grants.gov NOFOs (SpecStream, NeuralVerge, DataForB2B), and one building-permit public-records plugin (AutoScrape). GrantPulse owns a daily Grants.gov + USAspending index with a keyless test path, so a Dify builder can query real open grants before configuring any key.

## Feature baseline
- Multi-tool bundle: baseline (4 of 5 rivals: Public Records, NeuralVerge, AutoScrape, DataForB2B); ours: yes, 5 tools wired in `provider/grantpulse.yaml`, tested by `tests/test_dify_plugin.py::test_provider_and_tool_yaml_wire_up_all_five_tools`.
- Secret API key credential: baseline (4 of 5 rivals; OptimistFi and AutoScrape offer keyless previews); ours: yes, optional `api_key` secret-input with live validation, tested by `tests/test_dify_plugin.py::test_provider_validates_optional_key_modes`.
- README setup, usage, credentials, connection requirements, source link: baseline (5 of 5 rivals); ours: yes, tested by `tests/test_dify_plugin.py::test_readme_and_privacy_cover_marketplace_requirements`.
- PRIVACY.md: baseline (5 of 5 rivals); ours: yes, `dify-plugin/PRIVACY.md` referenced from `manifest.yaml`, tested by `tests/test_dify_plugin.py::test_manifest_has_required_marketplace_fields`.
- Official-source public records: differentiator (AutoScrape, OptimistFi); ours: yes, public Grants.gov API plus public USAspending.gov API, documented in `dify-plugin/README.md`.
- Keyless public preview: differentiator (AutoScrape, OptimistFi); ours: yes, live `tools/grantpulse_client.py` calls against `https://grants.listingrail.com/mcp` returned real grant rows for all five tools.
- No scraping or proxy account, standard-library HTTP client with 30 second timeout: differentiator (SpecStream, Public Records require accounts or paid runners); ours: yes, one fixed endpoint and timeout in `tools/grantpulse_client.py`, tested by `tests/test_dify_plugin.py::test_client_parses_mcp_response_and_sends_optional_key`.
- Docker/packaged marketplace validation: baseline (all accepted plugins pass the Marketplace toolkit); ours: yes, `dify-marketplace-toolkit` validator returned 0 blocking failures for `grantpulse-0.1.0.difypkg`.

## AI search (GEO/AEO)
- Is there a Dify plugin for live US federal grant opportunities?: answered by the manifest and README first paragraph: GrantPulse gives Dify agents, Chatflows, and Workflows live access to open US federal and SLED grant opportunities from Grants.gov.
- How do I find closing-soon federal grants in Dify?: answered by the README Tools table (`get_closing_soon_grants`) and the launch plan example prompt.
- Does the GrantPulse Dify plugin need an API key?: answered by README Credentials: no key is required for the free public tier (up to 10 rows per call); an optional Solo or Team API key unlocks up to 50 rows per call.
- Where does GrantPulse grant data come from?: answered by README and manifest: the public Grants.gov API, with historical agency award medians from the public USAspending.gov API.
- Can a Dify workflow compare federal grant award ceilings with historical agency medians?: answered by README Tools (`search_grants` returns `award_ceiling_usd` and `usaspending_agency_median_usd`) and the Workflow section.

## Rank after live
(day 7 and day 30 reads are appended here by the engine)
