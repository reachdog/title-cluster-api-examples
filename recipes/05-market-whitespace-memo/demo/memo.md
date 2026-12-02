# Market whitespace memo

Label: live run against API revision b03e832

Merchant questions (verbatim):

Questions from the Hearth and Wick demo shop:

1. Which of our product types have the most search demand?
2. Where do shoppers search for things we do not sell yet?

## Observed patterns

- Candle: tracked population 80460 products, 10845 merchants, 7144 brands (market_coverage, result 14c63d7b859fbe96225e7949b9384966b76ad5bb826573db45d3cecd0ff8a807). Counts, not sales.
- Candle: top-3 brand product share 0.005568 of 80460 products (seller_concentration, result 14c63d7b859fbe96225e7949b9384966b76ad5bb826573db45d3cecd0ff8a807). None
- Candle: 498 listings over 310 merchants for query 'Candle' (capped sample) (listing_density, result 14c63d7b859fbe96225e7949b9384966b76ad5bb826573db45d3cecd0ff8a807). all-query-word Atlas matches from clean stores; lexical supply, not identical products
- Candle gift set: tracked population 137 products, 98 merchants, 17 brands (market_coverage, result a02f59f951217582ab9f9165496c7d8e0ec74df747d697ae2d95fc371a6ddbb1). Counts, not sales.
- Candle gift set: top-3 brand product share 0.036496 of 137 products (seller_concentration, result a02f59f951217582ab9f9165496c7d8e0ec74df747d697ae2d95fc371a6ddbb1). None
- Candle gift set: 494 listings over 286 merchants for query 'Candle gift set' (capped sample) (listing_density, result a02f59f951217582ab9f9165496c7d8e0ec74df747d697ae2d95fc371a6ddbb1). all-query-word Atlas matches from clean stores; lexical supply, not identical products
- Candle Snuffer: tracked population 422 products, 316 merchants, 32 brands (market_coverage, result 7ee793ba9b1f0288e8bc4f4bd87290b8f52476d74325bd4a25aa653894a606e8). Counts, not sales.
- Candle Snuffer: top-3 brand product share 0.028436 of 422 products (seller_concentration, result 7ee793ba9b1f0288e8bc4f4bd87290b8f52476d74325bd4a25aa653894a606e8). None
- Candle Snuffer: 500 listings over 362 merchants for query 'Candle Snuffer' (capped sample) (listing_density, result 7ee793ba9b1f0288e8bc4f4bd87290b8f52476d74325bd4a25aa653894a606e8). all-query-word Atlas matches from clean stores; lexical supply, not identical products
- Candle Wick Trimmer: tracked population 163 products, 151 merchants, 8 brands (market_coverage, result 860e39e566bc3f679842301a07f012a74fb5e701cf8f51bb353c24e91822d95e). Counts, not sales.
- Candle Wick Trimmer: top-3 brand product share 0.018405 of 163 products (seller_concentration, result 860e39e566bc3f679842301a07f012a74fb5e701cf8f51bb353c24e91822d95e). None
- Candle Wick Trimmer: 253 listings over 215 merchants for query 'Candle Wick Trimmer' (listing_density, result 860e39e566bc3f679842301a07f012a74fb5e701cf8f51bb353c24e91822d95e). all-query-word Atlas matches from clean stores; lexical supply, not identical products
- Ceramic Wax Melt Warmer: 30 listings over 19 merchants for query 'Ceramic Wax Melt Warmer' (listing_density, result 359ff9817ee58d19097644c9f08af949dbacdd3914634c8610cc6e0c3a9de050). all-query-word Atlas matches from clean stores; lexical supply, not identical products
- Essential Oil Blend: tracked population 736 products, 209 merchants, 196 brands (market_coverage, result 420cd49d490de51360afdfada640c33b45e692d5afcbc0ff6fb7899347655a9c). Counts, not sales.
- Essential Oil Blend: top-3 brand product share 0.127717 of 736 products (seller_concentration, result 420cd49d490de51360afdfada640c33b45e692d5afcbc0ff6fb7899347655a9c). None
- Essential Oil Blend: 499 listings over 205 merchants for query 'Essential Oil Blend' (capped sample) (listing_density, result 420cd49d490de51360afdfada640c33b45e692d5afcbc0ff6fb7899347655a9c). all-query-word Atlas matches from clean stores; lexical supply, not identical products
- Essential Oil Diffuser: tracked population 138 products, 89 merchants, 33 brands (market_coverage, result f09db21b016023abcae0aa61f3575d780b19b38f9fd4fa69436716125f93ea80). Counts, not sales.
- Essential Oil Diffuser: top-3 brand product share 0.166667 of 138 products (seller_concentration, result f09db21b016023abcae0aa61f3575d780b19b38f9fd4fa69436716125f93ea80). None
- Essential Oil Diffuser: 497 listings over 258 merchants for query 'Essential Oil Diffuser' (capped sample) (listing_density, result f09db21b016023abcae0aa61f3575d780b19b38f9fd4fa69436716125f93ea80). all-query-word Atlas matches from clean stores; lexical supply, not identical products
- Glass Hurricane Candle Holder: 85 listings over 49 merchants for query 'Glass Hurricane Candle Holder' (listing_density, result 650504db575a9b1a516cb609918d681d70ea3fbe1ee473a8febbd3593f207c04). all-query-word Atlas matches from clean stores; lexical supply, not identical products
- Linen Spray: tracked population 108 products, 68 merchants, 24 brands (market_coverage, result e2e08da7b4c264b0401d08b7373f39d84c1c77904f304a68ab91e7c4d0a3ea05). Counts, not sales.
- Linen Spray: top-3 brand product share 0.074074 of 108 products (seller_concentration, result e2e08da7b4c264b0401d08b7373f39d84c1c77904f304a68ab91e7c4d0a3ea05). None
- Linen Spray: 495 listings over 353 merchants for query 'Linen Spray' (capped sample) (listing_density, result e2e08da7b4c264b0401d08b7373f39d84c1c77904f304a68ab91e7c4d0a3ea05). all-query-word Atlas matches from clean stores; lexical supply, not identical products
- Matches: tracked population 685 products, 417 merchants, 87 brands (market_coverage, result 5bd66f475add9108b2dc0a8b83691937215dab341e34648287fce4201364cd5e). Counts, not sales.
- Matches: top-3 brand product share 0.026277 of 685 products (seller_concentration, result 5bd66f475add9108b2dc0a8b83691937215dab341e34648287fce4201364cd5e). None
- Matches: 497 listings over 250 merchants for query 'Matches' (capped sample) (listing_density, result 5bd66f475add9108b2dc0a8b83691937215dab341e34648287fce4201364cd5e). all-query-word Atlas matches from clean stores; lexical supply, not identical products
- Pillar Candle: tracked population 1042 products, 258 merchants, 78 brands (market_coverage, result dd4215fff194337d995cbd07eb3716c517df592b60aa0404b24b491d1d4deec6). Counts, not sales.
- Pillar Candle: top-3 brand product share 0.071977 of 1042 products (seller_concentration, result dd4215fff194337d995cbd07eb3716c517df592b60aa0404b24b491d1d4deec6). None
- Pillar Candle: 497 listings over 222 merchants for query 'Pillar Candle' (capped sample) (listing_density, result dd4215fff194337d995cbd07eb3716c517df592b60aa0404b24b491d1d4deec6). all-query-word Atlas matches from clean stores; lexical supply, not identical products
- Reed Diffuser: tracked population 2356 products, 695 merchants, 461 brands (market_coverage, result 0bdc824f75b982872546a536459b07f49c9f01c0bb07a3091bdb1ab1b56c8f34). Counts, not sales.
- Reed Diffuser: top-3 brand product share 0.041171 of 2356 products (seller_concentration, result 0bdc824f75b982872546a536459b07f49c9f01c0bb07a3091bdb1ab1b56c8f34). None
- Reed Diffuser: 500 listings over 285 merchants for query 'Reed Diffuser' (capped sample) (listing_density, result 0bdc824f75b982872546a536459b07f49c9f01c0bb07a3091bdb1ab1b56c8f34). all-query-word Atlas matches from clean stores; lexical supply, not identical products
- Room Spray: tracked population 5087 products, 991 merchants, 715 brands (market_coverage, result da53d4d69b6a7c5d9b816cab50fcba50d69109ee5560530f12095b8af4ce5b40). Counts, not sales.
- Room Spray: top-3 brand product share 0.083153 of 5087 products (seller_concentration, result da53d4d69b6a7c5d9b816cab50fcba50d69109ee5560530f12095b8af4ce5b40). None
- Room Spray: 496 listings over 300 merchants for query 'Room Spray' (capped sample) (listing_density, result da53d4d69b6a7c5d9b816cab50fcba50d69109ee5560530f12095b8af4ce5b40). all-query-word Atlas matches from clean stores; lexical supply, not identical products
- Soy Wax Candle: 497 listings over 220 merchants for query 'Soy Wax Candle' (capped sample) (listing_density, result 1c8cbb7a4c8ecfff0110cd89f9912d19dd93ef2f810a9f6b09f2b2d6e9306b15). all-query-word Atlas matches from clean stores; lexical supply, not identical products
- Soy Wax Melts: tracked population 106 products, 33 merchants, 17 brands (market_coverage, result adf083e2ffc72a758788ba2243dca26719ab5028e48d415cd17a9cb6ab7e36a4). Counts, not sales.
- Soy Wax Melts: top-3 brand product share 0.028302 of 106 products (seller_concentration, result adf083e2ffc72a758788ba2243dca26719ab5028e48d415cd17a9cb6ab7e36a4). None
- Soy Wax Melts: 487 listings over 140 merchants for query 'Soy Wax Melts' (capped sample) (listing_density, result adf083e2ffc72a758788ba2243dca26719ab5028e48d415cd17a9cb6ab7e36a4). all-query-word Atlas matches from clean stores; lexical supply, not identical products
- Taper Candles: tracked population 675 products, 244 merchants, 70 brands (market_coverage, result 66b4a8021c2222370087f3600c1b89cc320aadc1ae19f139ea1b5815b1c01da9). Counts, not sales.
- Taper Candles: top-3 brand product share 0.035556 of 675 products (seller_concentration, result 66b4a8021c2222370087f3600c1b89cc320aadc1ae19f139ea1b5815b1c01da9). None
- Taper Candles: 499 listings over 286 merchants for query 'Taper Candles' (capped sample) (listing_density, result 66b4a8021c2222370087f3600c1b89cc320aadc1ae19f139ea1b5815b1c01da9). all-query-word Atlas matches from clean stores; lexical supply, not identical products
- Travel Tin Candle: tracked population 157 products, 60 merchants, 49 brands (market_coverage, result 5164a004730b99fb5b44a0a2c0c76b5b97e4b51dc5a1f2b8ed2a557cc80aec87). Counts, not sales.
- Travel Tin Candle: top-3 brand product share 0.063694 of 157 products (seller_concentration, result 5164a004730b99fb5b44a0a2c0c76b5b97e4b51dc5a1f2b8ed2a557cc80aec87). None
- Travel Tin Candle: 499 listings over 188 merchants for query 'Travel Tin Candle' (capped sample) (listing_density, result 5164a004730b99fb5b44a0a2c0c76b5b97e4b51dc5a1f2b8ed2a557cc80aec87). all-query-word Atlas matches from clean stores; lexical supply, not identical products
- Wooden Wick Candle: 500 listings over 79 merchants for query 'Wooden Wick Candle' (capped sample) (listing_density, result 824004d4c01c0c516e538083d0b058c60d7444939dbf5ca28a1f0b1582aa6fb6). all-query-word Atlas matches from clean stores; lexical supply, not identical products
- candles: 50 merchants sampled (capped) (merchant_type_assortment, result 3e51162ca4ea9d5467fd20aafd167ba3090ea962462e829111a628e8fc85c273). None
- candles: supply presence from 2025-01-01 to 2026-02-11, 59 weekly points (weekly_market_presence, result 3e51162ca4ea9d5467fd20aafd167ba3090ea962462e829111a628e8fc85c273). None
- home fragrance: 50 merchants sampled (capped) (merchant_type_assortment, result 7b2fe05f2958ec8b976c2bfc3d25e299a497008154d2d9b5a9fe88931e27dcad). None
- home fragrance: supply presence from 2025-01-01 to 2026-02-11, 59 weekly points (weekly_market_presence, result 7b2fe05f2958ec8b976c2bfc3d25e299a497008154d2d9b5a9fe88931e27dcad). None
- Candle Snuffer: keyword 'Reclaimed Candle Snuffer' volume 0, competition index 0.0, server heuristic score 0.0; supply 0 listings (demand_supply_opportunities).
- Candle Snuffer: keyword 'Sterling Candle Snuffer' volume 50, competition index 95.0, server heuristic score 0.130208; supply 3 listings (demand_supply_opportunities).
- Candle Wick Trimmer: keyword 'are wick trimmers necessary?' volume 0, competition index 0.0, server heuristic score 0.0; supply 0 listings (demand_supply_opportunities).
- Candle Wick Trimmer: keyword 'which candle trimming tool is best?' volume 0, competition index 0.0, server heuristic score 0.0; supply 0 listings (demand_supply_opportunities).
- Candle Wick Trimmer: keyword 'what’s the easiest wick cutter?' volume 0, competition index 0.0, server heuristic score 0.0; supply 0 listings (demand_supply_opportunities).
- Candle Wick Trimmer: keyword 'how to trim candle wicks?' volume 20, competition index 9.0, server heuristic score 2.0; supply 0 listings (demand_supply_opportunities).
- Candle Wick Trimmer: keyword 'which gadgets help candles last longer?' volume 0, competition index 0.0, server heuristic score 0.0; supply 0 listings (demand_supply_opportunities).
- Candle Wick Trimmer: keyword 'which candle tool is easiest to use?' volume 0, competition index 0.0, server heuristic score 0.0; supply 0 listings (demand_supply_opportunities).
- Candle Wick Trimmer: keyword 'best tools to fix candle flames?' volume 0, competition index 0.0, server heuristic score 0.0; supply 0 listings (demand_supply_opportunities).
- Candle Wick Trimmer: keyword 'which tool improves candle burning?' volume 0, competition index 0.0, server heuristic score 0.0; supply 0 listings (demand_supply_opportunities).
- Candle Wick Trimmer: keyword "what's the top candle tool?" volume 0, competition index 0.0, server heuristic score 0.0; supply 0 listings (demand_supply_opportunities).
- Candle Wick Trimmer: keyword 'how do I prevent soot on candles?' volume 0, competition index 0.0, server heuristic score 0.0; supply 0 listings (demand_supply_opportunities).
- Candle Wick Trimmer: keyword 'candle wick trimmer' volume 12100, competition index 100.0, server heuristic score 0.471661; supply 253 listings (demand_supply_opportunities).
- Candle Wick Trimmer: keyword 'How to prevent candle tunneling?' volume 260, competition index 15.0, server heuristic score 16.25; supply 0 listings (demand_supply_opportunities).
- Candle Wick Trimmer: keyword 'How to make a candle burn evenly?' volume 590, competition index 20.0, server heuristic score 28.095238; supply 0 listings (demand_supply_opportunities).
- Candle gift set: keyword 'What candles make the house smell nice?' volume 0, competition index 0.0, server heuristic score 0.0; supply 0 listings (demand_supply_opportunities).
- Candle gift set: keyword 'Candles for relaxing night?' volume 0, competition index 0.0, server heuristic score 0.0; supply 1 listings (demand_supply_opportunities).
- Candle gift set: keyword 'Best scented candle gift set?' volume 10, competition index 0.0, server heuristic score 5.0; supply 1 listings (demand_supply_opportunities).
- Candle gift set: keyword 'How to choose a good candle set?' volume 0, competition index 0.0, server heuristic score 0.0; supply 0 listings (demand_supply_opportunities).
- Candle gift set: keyword 'Best smelling candle sets?' volume 0, competition index 0.0, server heuristic score 0.0; supply 0 listings (demand_supply_opportunities).

## Evidence limitations

- Candle is a representative subject: not every selected member of its groups returned this product type.
- Candle gift set is a representative subject: not every selected member of its groups returned this product type.
- Candle Snuffer is a representative subject: not every selected member of its groups returned this product type.
- Candle Wick Trimmer is a representative subject: not every selected member of its groups returned this product type.
- Ceramic Wax Melt Warmer is a representative subject: not every selected member of its groups returned this product type.
- Essential Oil Blend is a representative subject: not every selected member of its groups returned this product type.
- Essential Oil Diffuser is a representative subject: not every selected member of its groups returned this product type.
- Glass Hurricane Candle Holder is a representative subject: not every selected member of its groups returned this product type.
- Linen Spray is a representative subject: not every selected member of its groups returned this product type.
- Matches is a representative subject: not every selected member of its groups returned this product type.
- Pillar Candle is a representative subject: not every selected member of its groups returned this product type.
- Reed Diffuser is a representative subject: not every selected member of its groups returned this product type.
- Room Spray is a representative subject: not every selected member of its groups returned this product type.
- Soy Wax Candle is a representative subject: not every selected member of its groups returned this product type.
- Soy Wax Melts is a representative subject: not every selected member of its groups returned this product type.
- Taper Candles is a representative subject: not every selected member of its groups returned this product type.
- Travel Tin Candle is a representative subject: not every selected member of its groups returned this product type.
- Wooden Wick Candle is a representative subject: not every selected member of its groups returned this product type.
- Candle: capped_sample: listing_density sample hit its cap; counts are a bounded sample
- Candle gift set: capped_sample: listing_density sample hit its cap; counts are a bounded sample
- Candle Snuffer: capped_sample: listing_density sample hit its cap; counts are a bounded sample
- Ceramic Wax Melt Warmer: no_data: market_coverage returned no data; this is not zero competition
- Ceramic Wax Melt Warmer: no_data: seller_concentration returned no data; this is not zero competition
- Essential Oil Blend: capped_sample: demand_supply_opportunities sample hit its cap; counts are a bounded sample
- Essential Oil Blend: capped_sample: listing_density sample hit its cap; counts are a bounded sample
- Essential Oil Diffuser: capped_sample: demand_supply_opportunities sample hit its cap; counts are a bounded sample
- Essential Oil Diffuser: capped_sample: listing_density sample hit its cap; counts are a bounded sample
- Glass Hurricane Candle Holder: no_data: market_coverage returned no data; this is not zero competition
- Glass Hurricane Candle Holder: no_data: seller_concentration returned no data; this is not zero competition
- Linen Spray: capped_sample: listing_density sample hit its cap; counts are a bounded sample
- Matches: capped_sample: listing_density sample hit its cap; counts are a bounded sample
- Pillar Candle: capped_sample: listing_density sample hit its cap; counts are a bounded sample
- Reed Diffuser: capped_sample: demand_supply_opportunities sample hit its cap; counts are a bounded sample
- Reed Diffuser: capped_sample: listing_density sample hit its cap; counts are a bounded sample
- Room Spray: capped_sample: listing_density sample hit its cap; counts are a bounded sample
- Soy Wax Candle: no_data: market_coverage returned no data; this is not zero competition
- Soy Wax Candle: capped_sample: demand_supply_opportunities sample hit its cap; counts are a bounded sample
- Soy Wax Candle: no_data: seller_concentration returned no data; this is not zero competition
- Soy Wax Candle: capped_sample: listing_density sample hit its cap; counts are a bounded sample
- Soy Wax Melts: capped_sample: listing_density sample hit its cap; counts are a bounded sample
- Taper Candles: capped_sample: demand_supply_opportunities sample hit its cap; counts are a bounded sample
- Taper Candles: capped_sample: listing_density sample hit its cap; counts are a bounded sample
- Travel Tin Candle: capped_sample: demand_supply_opportunities sample hit its cap; counts are a bounded sample
- Travel Tin Candle: capped_sample: listing_density sample hit its cap; counts are a bounded sample
- Wooden Wick Candle: no_data: market_coverage returned no data; this is not zero competition
- Wooden Wick Candle: no_data: seller_concentration returned no data; this is not zero competition
- Wooden Wick Candle: capped_sample: listing_density sample hit its cap; counts are a bounded sample
- candles: capped_sample: merchant_type_assortment sample hit its cap; counts are a bounded sample
- home fragrance: capped_sample: merchant_type_assortment sample hit its cap; counts are a bounded sample

## Next investigations

- Investigate 'Reclaimed Candle Snuffer' for Candle Snuffer: rests on volume 0 and supply 0 listings; unknowns: the score is a heuristic; supply sample not capped; no price or margin data.
- Investigate 'Sterling Candle Snuffer' for Candle Snuffer: rests on volume 50 and supply 3 listings; unknowns: the score is a heuristic; supply sample not capped; no price or margin data.
- Investigate 'are wick trimmers necessary?' for Candle Wick Trimmer: rests on volume 0 and supply 0 listings; unknowns: the score is a heuristic; supply sample not capped; no price or margin data.
- Investigate 'which candle trimming tool is best?' for Candle Wick Trimmer: rests on volume 0 and supply 0 listings; unknowns: the score is a heuristic; supply sample not capped; no price or margin data.
- Investigate 'what’s the easiest wick cutter?' for Candle Wick Trimmer: rests on volume 0 and supply 0 listings; unknowns: the score is a heuristic; supply sample not capped; no price or margin data.
- Check why Ceramic Wax Melt Warmer has no tracked data for a section; an untracked subject may be a gap in coverage, not a gap in the market.
