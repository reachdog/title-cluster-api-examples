# Python script library

Small scripts for the Reach Dog API. Each one asks for one field, or for a group of fields that answer one business question, and comes with the saved output of a real run.

- [Title fields](#title-fields)
- [Market research fields](#market-research-fields)
- [Content fields](#content-fields)
- [Catalog outputs](#catalog-outputs)
- [Groups of fields](#groups-of-fields)

Every script here also has a page on reach.dog with the request it sends and the response it got back: https://reach.dog/developers/examples

## Set up

```
cd examples/python
pip install -r requirements.txt
```

Put `TITLE_API_KEY=your_key` in a `.env` file at the repo root. Get a key at https://platform.reach.dog/keys

Run any script without arguments to try it on a demo product, or pass your own:

```
python parameters/missing_attributes.py "Beeswax Taper Candles Set of 4 Natural"
python groups/catalog_cleanup.py --csv my-catalog.csv --limit 20
```

Add `--help` to see the options of a script.

## Title fields

Send one product title. Saved requests and responses on reach.dog: [what the product is](https://reach.dog/developers/examples/fields-what-the-product-is), [who buys it and why](https://reach.dog/developers/examples/fields-who-buys-it-and-why), [how shoppers search](https://reach.dog/developers/examples/fields-how-shoppers-search).

| Script | What you get | Sample |
|---|---|---|
| [title.py](parameters/title.py) | The title you sent, unchanged | [sample](samples/parameters/title.json) |
| [product_type.py](parameters/product_type.py) | What the product is, as a short phrase | [sample](samples/parameters/product_type.json) |
| [brand.py](parameters/brand.py) | The brand named in the title | [sample](samples/parameters/brand.json) |
| [attributes.py](parameters/attributes.py) | The facts the title states, as names and values | [sample](samples/parameters/attributes.json) |
| [categories.py](parameters/categories.py) | Shopping categories the product belongs in | [sample](samples/parameters/categories.json) |
| [use_cases.py](parameters/use_cases.py) | What shoppers use the product for | [sample](samples/parameters/use_cases.json) |
| [occasions.py](parameters/occasions.py) | Events and occasions the product suits | [sample](samples/parameters/occasions.json) |
| [audiences.py](parameters/audiences.py) | Who the product is for | [sample](samples/parameters/audiences.json) |
| [seasons.py](parameters/seasons.py) | Seasons the product is relevant to | [sample](samples/parameters/seasons.json) |
| [where.py](parameters/where.py) | Places the product is used | [sample](samples/parameters/where.json) |
| [why.py](parameters/why.py) | Reasons shoppers want the product | [sample](samples/parameters/why.json) |
| [how.py](parameters/how.py) | How the product is used | [sample](samples/parameters/how.json) |
| [intent_phrases.py](parameters/intent_phrases.py) | Phrases for what a shopper is trying to do | [sample](samples/parameters/intent_phrases.json) |
| [long_tail_keywords.py](parameters/long_tail_keywords.py) | Longer, more specific keywords for the product | [sample](samples/parameters/long_tail_keywords.json) |
| [buyer_questions.py](parameters/buyer_questions.py) | Questions shoppers ask about this kind of product | [sample](samples/parameters/buyer_questions.json) |
| [search_phrases.py](parameters/search_phrases.py) | Keywords shoppers search for the product | [sample](samples/parameters/search_phrases.json) |
| [synonyms.py](parameters/synonyms.py) | Other names shoppers use for the product | [sample](samples/parameters/synonyms.json) |
| [cluster_ids.py](parameters/cluster_ids.py) | Ids of related product clusters | [sample](samples/parameters/cluster_ids.json) |
| [category_paths.py](parameters/category_paths.py) | Breadcrumbs that lead to the product | [sample](samples/parameters/category_paths.json) |
| [taxonomy_mappings.py](parameters/taxonomy_mappings.py) | The Reach Dog category that fits the product best | [sample](samples/parameters/taxonomy_mappings.json) |
| [collection_suggestions.py](parameters/collection_suggestions.py) | Store collections the product could join | [sample](samples/parameters/collection_suggestions.json) |
| [facets.py](parameters/facets.py) | Filter values found in the title | [sample](samples/parameters/facets.json) |
| [related_product_types.py](parameters/related_product_types.py) | Products shoppers often need with this one | [sample](samples/parameters/related_product_types.json) |
| [alternative_product_types.py](parameters/alternative_product_types.py) | Products a shopper might choose instead | [sample](samples/parameters/alternative_product_types.json) |
| [compatibility.py](parameters/compatibility.py) | What the title says the product works with | [sample](samples/parameters/compatibility.json) |
| [variant_dimensions.py](parameters/variant_dimensions.py) | The ways the product could come in different versions | [sample](samples/parameters/variant_dimensions.json) |
| [missing_attributes.py](parameters/missing_attributes.py) | Facts a shopper would want that the title leaves out | [sample](samples/parameters/missing_attributes.json) |
| [localized_terms.py](parameters/localized_terms.py) | Suggested wording for another country | [sample](samples/parameters/localized_terms.json) |
| [cpc.py](parameters/cpc.py) | Estimated cost per click for each keyword | [sample](samples/parameters/cpc.json) |
| [search_volume.py](parameters/search_volume.py) | Average monthly searches for each keyword | [sample](samples/parameters/search_volume.json) |
| [paid_search_competition.py](parameters/paid_search_competition.py) | How contested each keyword is in paid search | [sample](samples/parameters/paid_search_competition.json) |
| [demand_trend.py](parameters/demand_trend.py) | The change in searches between two periods | [sample](samples/parameters/demand_trend.json) |
| [monthly_demand.py](parameters/monthly_demand.py) | Searches for each keyword, month by month | [sample](samples/parameters/monthly_demand.json) |
| [keyword_intent_stages.py](parameters/keyword_intent_stages.py) | Where each keyword sits in the buying journey | [sample](samples/parameters/keyword_intent_stages.json) |
| [keyword_bid_range.py](parameters/keyword_bid_range.py) | The low and high top-of-page bid for each keyword | [sample](samples/parameters/keyword_bid_range.json) |
| [competition_index.py](parameters/competition_index.py) | Paid search competition from 0 to 100 | [sample](samples/parameters/competition_index.json) |
| [keyword_graph_coverage.py](parameters/keyword_graph_coverage.py) | Whether each keyword is linked to a product cluster | [sample](samples/parameters/keyword_graph_coverage.json) |
| [keyword_product_matches.py](parameters/keyword_product_matches.py) | Which keywords share words with your product | [sample](samples/parameters/keyword_product_matches.json) |

## Market research fields

Ask about a product type, category, brand or shopping occasion. Saved requests and responses on reach.dog: [market research field examples](https://reach.dog/developers/examples/fields-market-research).

| Script | What you get | Sample |
|---|---|---|
| [search_phrases_research.py](parameters/search_phrases_research.py) | Keywords shoppers search in a market | [sample](samples/parameters/search_phrases_research.json) |
| [category_paths_research.py](parameters/category_paths_research.py) | Every shopping path from an occasion, season, use or audience | [sample](samples/parameters/category_paths_research.json) |
| [demand_trend_research.py](parameters/demand_trend_research.py) | The change in searches across a market | [sample](samples/parameters/demand_trend_research.json) |
| [geographic_demand.py](parameters/geographic_demand.py) | Searches for a product in one country | [sample](samples/parameters/geographic_demand.json) |
| [market_coverage.py](parameters/market_coverage.py) | How many products, merchants and brands are in a market | [sample](samples/parameters/market_coverage.json) |
| [demand_supply_opportunities.py](parameters/demand_supply_opportunities.py) | Keywords with demand but few listings | [sample](samples/parameters/demand_supply_opportunities.json) |
| [segment_attribute_distribution.py](parameters/segment_attribute_distribution.py) | How listings split by colour, material, season and use | [sample](samples/parameters/segment_attribute_distribution.json) |
| [brand_presence.py](parameters/brand_presence.py) | The brands in a market and their share of listings | [sample](samples/parameters/brand_presence.json) |
| [seller_concentration.py](parameters/seller_concentration.py) | Products per merchant and the share held by the top brands | [sample](samples/parameters/seller_concentration.json) |
| [merchant_type_assortment.py](parameters/merchant_type_assortment.py) | A sample of stores in a category and what kind they are | [sample](samples/parameters/merchant_type_assortment.json) |
| [intent_dimension_profile.py](parameters/intent_dimension_profile.py) | The top product clusters, questions and keywords in a category | [sample](samples/parameters/intent_dimension_profile.json) |
| [dimension_cooccurrence.py](parameters/dimension_cooccurrence.py) | The occasions, seasons, uses and audiences linked to a category | [sample](samples/parameters/dimension_cooccurrence.json) |
| [weekly_market_presence.py](parameters/weekly_market_presence.py) | How many products a category holds, week by week | [sample](samples/parameters/weekly_market_presence.json) |
| [listing_density.py](parameters/listing_density.py) | How many listings and merchants match a search | [sample](samples/parameters/listing_density.json) |
| [comparable_listings.py](parameters/comparable_listings.py) | Stored listings of the same product type | [sample](samples/parameters/comparable_listings.json) |

## Content fields

Each script reads the title first, then writes from that saved result. Saved requests and responses on reach.dog: [content field examples](https://reach.dog/developers/examples/fields-content).

| Script | What you get | Sample |
|---|---|---|
| [ad_topics.py](parameters/ad_topics.py) | Paid search ad ideas | [sample](samples/parameters/ad_topics.json) |
| [blog_topics.py](parameters/blog_topics.py) | Blog article ideas | [sample](samples/parameters/blog_topics.json) |
| [video_topics.py](parameters/video_topics.py) | Short and long video ideas | [sample](samples/parameters/video_topics.json) |
| [content_prompts.py](parameters/content_prompts.py) | Writing prompts you can paste into an AI model | [sample](samples/parameters/content_prompts.json) |
| [keyword_content_groups.py](parameters/keyword_content_groups.py) | Keywords sorted into content themes | [sample](samples/parameters/keyword_content_groups.json) |
| [buyer_journey_questions.py](parameters/buyer_journey_questions.py) | Questions shoppers ask at each buying stage | [sample](samples/parameters/buyer_journey_questions.json) |
| [audience_fit.py](parameters/audience_fit.py) | Who the product suits and what they need | [sample](samples/parameters/audience_fit.json) |
| [content_brief.py](parameters/content_brief.py) | A brief with the objective, audience and key points | [sample](samples/parameters/content_brief.json) |
| [content_drafts.py](parameters/content_drafts.py) | Draft copy | [sample](samples/parameters/content_drafts.json) |
| [first_test.py](parameters/first_test.py) | One simple test to run first | [sample](samples/parameters/first_test.json) |

## Catalog outputs

Send a CSV with a `title` column, up to 500 products. The script shows a quote and waits for your yes before it runs. Saved requests and responses on reach.dog: [catalog output examples](https://reach.dog/developers/examples/fields-catalog-outputs).

| Script | What you get | Sample |
|---|---|---|
| [catalog_summary.py](parameters/catalog_summary.py) | A profile of your catalog | [sample](samples/parameters/catalog_summary.json) |
| [catalog_dimension_summary.py](parameters/catalog_dimension_summary.py) | Every attribute across your catalog, with product counts | [sample](samples/parameters/catalog_dimension_summary.json) |
| [catalog_groups.py](parameters/catalog_groups.py) | Ways to group your catalog | [sample](samples/parameters/catalog_groups.json) |
| [group_members.py](parameters/group_members.py) | The products in each group | [sample](samples/parameters/group_members.json) |
| [ungrouped_items.py](parameters/ungrouped_items.py) | Products that fit no group | [sample](samples/parameters/ungrouped_items.json) |
| [catalog_products.py](parameters/catalog_products.py) | Prepared product records and catalog health | [sample](samples/parameters/catalog_products.json) |
| [catalog_briefing.py](parameters/catalog_briefing.py) | A short briefing on your catalog | [sample](samples/parameters/catalog_briefing.json) |
| [catalog_questions.py](parameters/catalog_questions.py) | Questions worth asking about your catalog | [sample](samples/parameters/catalog_questions.json) |
| [catalog_ghost_opportunities.py](parameters/catalog_ghost_opportunities.py) | Products that may be missing searches | [sample](samples/parameters/catalog_ghost_opportunities.json) |
| [catalog_keyword_opportunities.py](parameters/catalog_keyword_opportunities.py) | Measured keywords for your top categories | [sample](samples/parameters/catalog_keyword_opportunities.json) |
| [catalog_content_ideas.py](parameters/catalog_content_ideas.py) | Content ideas for your catalog | [sample](samples/parameters/catalog_content_ideas.json) |

## Groups of fields

Some scripts chain requests: they read a title, then use the saved result for market research or content.

| Script | What you get | Fields | Sample | On reach.dog |
|---|---|---|---|---|
| [catalog_cleanup.py](groups/catalog_cleanup.py) | A to-do list for your catalog team | `title`, `product_type`, `brand`, `attributes`, `variant_dimensions`, `missing_attributes`, `cluster_ids` | [sample](samples/groups/catalog_cleanup.json) | [page](https://reach.dog/developers/examples/catalog-cleanup) |
| [store_navigation.py](groups/store_navigation.py) | Breadcrumbs, filters, collections and search synonyms | `categories`, `category_paths`, `facets`, `collection_suggestions`, `synonyms`, `taxonomy_mappings` | [sample](samples/groups/store_navigation.json) | [page](https://reach.dog/developers/examples/store-navigation) |
| [buyer_profile.py](groups/buyer_profile.py) | Who buys it, when, where, what for and why | `audiences`, `use_cases`, `occasions`, `seasons`, `where`, `why`, `how` | [sample](samples/groups/buyer_profile.json) | [page](https://reach.dog/developers/examples/buyer-profile) |
| [seo_keyword_plan.py](groups/seo_keyword_plan.py) | Keywords by buying stage, with questions to answer | `search_phrases`, `long_tail_keywords`, `intent_phrases`, `buyer_questions`, `keyword_intent_stages`, `keyword_graph_coverage`, `keyword_product_matches` | [sample](samples/groups/seo_keyword_plan.json) | [page](https://reach.dog/developers/examples/seo-keyword-plan) |
| [paid_search_plan.py](groups/paid_search_plan.py) | Keywords with volume, cost and competition | `search_volume`, `cpc`, `keyword_bid_range`, `paid_search_competition`, `competition_index` | [sample](samples/groups/paid_search_plan.json) | [page](https://reach.dog/developers/examples/paid-search-plan) |
| [demand_calendar.py](groups/demand_calendar.py) | Busiest months, the recent trend and category supply | `monthly_demand`, `demand_trend`, `weekly_market_presence`, `taxonomy_mappings` | [sample](samples/groups/demand_calendar.json) | [page](https://reach.dog/developers/examples/demand-calendar) |
| [cross_sell.py](groups/cross_sell.py) | Add-ons, alternatives and what the product works with | `related_product_types`, `alternative_product_types`, `compatibility` | [sample](samples/groups/cross_sell.json) | [page](https://reach.dog/developers/examples/cross-sell-and-bundles) |
| [market_entry_check.py](groups/market_entry_check.py) | How big and how crowded a market is | `market_coverage`, `brand_presence`, `seller_concentration`, `segment_attribute_distribution`, `listing_density`, `comparable_listings`, `demand_supply_opportunities`, `product_type` | [sample](samples/groups/market_entry_check.json) | [page](https://reach.dog/developers/examples/market-entry-check) |
| [category_planning.py](groups/category_planning.py) | What shoppers want from a category and who sells it | `intent_dimension_profile`, `dimension_cooccurrence`, `merchant_type_assortment` | [sample](samples/groups/category_planning.json) | [page](https://reach.dog/developers/examples/category-planning) |
| [new_country_check.py](groups/new_country_check.py) | Local wording and searches in one country | `localized_terms`, `geographic_demand`, `product_type` | [sample](samples/groups/new_country_check.json) | [page](https://reach.dog/developers/examples/new-country-check) |
| [content_kit.py](groups/content_kit.py) | Ad, blog and video ideas, a brief and a draft | All 10 content fields | [sample](samples/groups/content_kit.json) | [page](https://reach.dog/developers/examples/content-kit) |
| [whole_catalog_review.py](groups/whole_catalog_review.py) | Every catalog output for a store in one run | All 11 catalog outputs | [sample](samples/groups/whole_catalog_review.json) | [page](https://reach.dog/developers/examples/whole-catalog-review) |

## About the samples

- The products come from Hearth and Wick, a made-up candle shop in [workflows/demo](../../workflows/demo). `brand` and `compatibility` use made-up titles that name a brand and a host product.
- The answers are real API responses, saved with the request that produced them.
- Lists are cut to their first 10 rows. `first_10_of` gives the full length.
- Names and links of real stores, and the titles of their products, are replaced with `hidden`. Your own runs show them. Brand names stay.
- An empty list or null is a real answer. It means nothing was found for that product.
- Your results can differ between runs, because a model writes some fields and search figures change.

Pass `--save-sample` to record your own run.

## First steps

[quickstart.py](quickstart.py), [keyword_demand.py](keyword_demand.py) and [handling_boundaries.py](handling_boundaries.py) show a first call, keyword figures and error handling.

Check the library without calling the API:

```
python -m unittest discover tests
```
