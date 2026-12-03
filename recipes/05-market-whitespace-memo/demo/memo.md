# Market whitespace memo

Label: live run against API revision b03e832

Merchant questions (verbatim):

Questions from the Hearth and Wick demo shop:

1. Which of our product types have the most search demand?
2. Where do shoppers search for things we do not sell yet?

## Observed patterns

- Candle Gift Set: tracked population 137 products, 98 merchants, 17 brands (market_coverage, result ab3aeb0e1220e97e88bdf36e86fa594508fc3c82af5101930c2ceae35ff6c3f0). Counts, not sales.
- Candle Gift Set: top-3 brand product share 0.036496 of 137 products (seller_concentration, result ab3aeb0e1220e97e88bdf36e86fa594508fc3c82af5101930c2ceae35ff6c3f0). None
- Candle Gift Set: 494 listings over 286 merchants for query 'Candle Gift Set' (capped sample) (listing_density, result ab3aeb0e1220e97e88bdf36e86fa594508fc3c82af5101930c2ceae35ff6c3f0). all-query-word Atlas matches from clean stores; lexical supply, not identical products
- Candle Snuffer: tracked population 422 products, 316 merchants, 32 brands (market_coverage, result eac9a4b3688c5d660bb28d08e7959651956e80bb2ce706a084256a60cf70a48a). Counts, not sales.
- Candle Snuffer: top-3 brand product share 0.028436 of 422 products (seller_concentration, result eac9a4b3688c5d660bb28d08e7959651956e80bb2ce706a084256a60cf70a48a). None
- Candle Snuffer: 500 listings over 362 merchants for query 'Candle Snuffer' (capped sample) (listing_density, result eac9a4b3688c5d660bb28d08e7959651956e80bb2ce706a084256a60cf70a48a). all-query-word Atlas matches from clean stores; lexical supply, not identical products
- Candle Wick Trimmer: tracked population 163 products, 151 merchants, 8 brands (market_coverage, result f749b361a4bfd4fdf4ea57720d3e4c50ca2b3e07a21c5f6b3a74975d4e8c585c). Counts, not sales.
- Candle Wick Trimmer: top-3 brand product share 0.018405 of 163 products (seller_concentration, result f749b361a4bfd4fdf4ea57720d3e4c50ca2b3e07a21c5f6b3a74975d4e8c585c). None
- Candle Wick Trimmer: 253 listings over 215 merchants for query 'Candle Wick Trimmer' (listing_density, result f749b361a4bfd4fdf4ea57720d3e4c50ca2b3e07a21c5f6b3a74975d4e8c585c). all-query-word Atlas matches from clean stores; lexical supply, not identical products
- Essential Oil Blend: tracked population 736 products, 209 merchants, 196 brands (market_coverage, result 210505ef46f8d775e75e5759583476a8fa75c87ab45c1d6a5a503b3ac1798842). Counts, not sales.
- Essential Oil Blend: top-3 brand product share 0.127717 of 736 products (seller_concentration, result 210505ef46f8d775e75e5759583476a8fa75c87ab45c1d6a5a503b3ac1798842). None
- Essential Oil Blend: 499 listings over 205 merchants for query 'Essential Oil Blend' (capped sample) (listing_density, result 210505ef46f8d775e75e5759583476a8fa75c87ab45c1d6a5a503b3ac1798842). all-query-word Atlas matches from clean stores; lexical supply, not identical products
- Glass Hurricane Candle Holder: 85 listings over 49 merchants for query 'Glass Hurricane Candle Holder' (listing_density, result 518598aa2456d7a65ac4ba57751a9bd6ab194d53b74b1148d84bcb44885635ae). all-query-word Atlas matches from clean stores; lexical supply, not identical products
- Linen Spray: tracked population 108 products, 68 merchants, 24 brands (market_coverage, result e8ea394dcb39bb0718b9c67c72c7f8095e45688ba2ee7b2109417d037593c86d). Counts, not sales.
- Linen Spray: top-3 brand product share 0.074074 of 108 products (seller_concentration, result e8ea394dcb39bb0718b9c67c72c7f8095e45688ba2ee7b2109417d037593c86d). None
- Linen Spray: 495 listings over 353 merchants for query 'Linen Spray' (capped sample) (listing_density, result e8ea394dcb39bb0718b9c67c72c7f8095e45688ba2ee7b2109417d037593c86d). all-query-word Atlas matches from clean stores; lexical supply, not identical products
- Matches: tracked population 685 products, 417 merchants, 87 brands (market_coverage, result e1b3f0a663b61333f3a44867f57f2d7e2c629c1f352026a4ad9d17fd206f2f19). Counts, not sales.
- Matches: top-3 brand product share 0.026277 of 685 products (seller_concentration, result e1b3f0a663b61333f3a44867f57f2d7e2c629c1f352026a4ad9d17fd206f2f19). None
- Matches: 497 listings over 250 merchants for query 'Matches' (capped sample) (listing_density, result e1b3f0a663b61333f3a44867f57f2d7e2c629c1f352026a4ad9d17fd206f2f19). all-query-word Atlas matches from clean stores; lexical supply, not identical products
- Pillar Candle: tracked population 1042 products, 258 merchants, 78 brands (market_coverage, result 80d3bea0ac62e09d936840884da29551bb5d7dd08ffdd9d41ce88df1d30447a3). Counts, not sales.
- Pillar Candle: top-3 brand product share 0.071977 of 1042 products (seller_concentration, result 80d3bea0ac62e09d936840884da29551bb5d7dd08ffdd9d41ce88df1d30447a3). None
- Pillar Candle: 497 listings over 222 merchants for query 'Pillar Candle' (capped sample) (listing_density, result 80d3bea0ac62e09d936840884da29551bb5d7dd08ffdd9d41ce88df1d30447a3). all-query-word Atlas matches from clean stores; lexical supply, not identical products
- Reed Diffuser: tracked population 2356 products, 695 merchants, 461 brands (market_coverage, result e0fd1f8a75ef301e84133b86af2fa9f1432bdbccae1b845abda51bfbfddcff21). Counts, not sales.
- Reed Diffuser: top-3 brand product share 0.041171 of 2356 products (seller_concentration, result e0fd1f8a75ef301e84133b86af2fa9f1432bdbccae1b845abda51bfbfddcff21). None
- Reed Diffuser: 500 listings over 285 merchants for query 'Reed Diffuser' (capped sample) (listing_density, result e0fd1f8a75ef301e84133b86af2fa9f1432bdbccae1b845abda51bfbfddcff21). all-query-word Atlas matches from clean stores; lexical supply, not identical products
- Room Spray: tracked population 5087 products, 991 merchants, 715 brands (market_coverage, result bc671d19a7dcf4f78e9c7ad7ec0ee2e0015d591524b1dc4e6e6f7c7d9448d16a). Counts, not sales.
- Room Spray: top-3 brand product share 0.083153 of 5087 products (seller_concentration, result bc671d19a7dcf4f78e9c7ad7ec0ee2e0015d591524b1dc4e6e6f7c7d9448d16a). None
- Room Spray: 496 listings over 300 merchants for query 'Room Spray' (capped sample) (listing_density, result bc671d19a7dcf4f78e9c7ad7ec0ee2e0015d591524b1dc4e6e6f7c7d9448d16a). all-query-word Atlas matches from clean stores; lexical supply, not identical products
- Soy Wax Candle: 497 listings over 220 merchants for query 'Soy Wax Candle' (capped sample) (listing_density, result da3229c05d6ef88f4343a752a474a3f6a5058fb69381c46d385e839622207992). all-query-word Atlas matches from clean stores; lexical supply, not identical products
- Soy Wax Melts: tracked population 106 products, 33 merchants, 17 brands (market_coverage, result faa698cc6b038a56d8ba10bebb71df5c65382405418fa9f1baccb54304343066). Counts, not sales.
- Soy Wax Melts: top-3 brand product share 0.028302 of 106 products (seller_concentration, result faa698cc6b038a56d8ba10bebb71df5c65382405418fa9f1baccb54304343066). None
- Soy Wax Melts: 487 listings over 140 merchants for query 'Soy Wax Melts' (capped sample) (listing_density, result faa698cc6b038a56d8ba10bebb71df5c65382405418fa9f1baccb54304343066). all-query-word Atlas matches from clean stores; lexical supply, not identical products
- Taper Candles: tracked population 675 products, 244 merchants, 70 brands (market_coverage, result 017cba99b886161731140c7f60f7c30b8c00a030d97578b4702bf2b5467ec28d). Counts, not sales.
- Taper Candles: top-3 brand product share 0.035556 of 675 products (seller_concentration, result 017cba99b886161731140c7f60f7c30b8c00a030d97578b4702bf2b5467ec28d). None
- Taper Candles: 499 listings over 286 merchants for query 'Taper Candles' (capped sample) (listing_density, result 017cba99b886161731140c7f60f7c30b8c00a030d97578b4702bf2b5467ec28d). all-query-word Atlas matches from clean stores; lexical supply, not identical products
- Three Wick Candle: 79 listings over 48 merchants for query 'Three Wick Candle' (listing_density, result 8ff7cf2a72caf771408647fea5659b9358597554c4c4b8e372957a1c95d865fc). all-query-word Atlas matches from clean stores; lexical supply, not identical products
- Travel Tin Candle: tracked population 157 products, 60 merchants, 49 brands (market_coverage, result c98611012e918d445d0ba31003a9eb63ce07b31b39878b94b0cc59dd177815ae). Counts, not sales.
- Travel Tin Candle: top-3 brand product share 0.063694 of 157 products (seller_concentration, result c98611012e918d445d0ba31003a9eb63ce07b31b39878b94b0cc59dd177815ae). None
- Travel Tin Candle: 499 listings over 188 merchants for query 'Travel Tin Candle' (capped sample) (listing_density, result c98611012e918d445d0ba31003a9eb63ce07b31b39878b94b0cc59dd177815ae). all-query-word Atlas matches from clean stores; lexical supply, not identical products
- Ultrasonic Essential Oil Diffuser: 294 listings over 146 merchants for query 'Ultrasonic Essential Oil Diffuser' (listing_density, result a0a637b7903b791e3d843268a5ce7c7f707443e64ef7612fbab25b042beff94e). all-query-word Atlas matches from clean stores; lexical supply, not identical products
- Wax Melt Warmer: 499 listings over 130 merchants for query 'Wax Melt Warmer' (capped sample) (listing_density, result b96293cf1fd47161162bbcc1aa947a0a34f9da12004073a0d478d4a1aa7f0bc1). all-query-word Atlas matches from clean stores; lexical supply, not identical products
- Wooden Wick Candle: 500 listings over 79 merchants for query 'Wooden Wick Candle' (capped sample) (listing_density, result 964c67a2480444b030255282879f3e7676985990894d7ee219eb325d5e770858). all-query-word Atlas matches from clean stores; lexical supply, not identical products
- candles: 50 merchants sampled (capped) (merchant_type_assortment, result fc457b21ecc271478763faf0e8b7997524978f87d21b0772f21820e8f7dd384e). None
- candles: supply presence from 2025-01-01 to 2026-02-11, 59 weekly points (weekly_market_presence, result fc457b21ecc271478763faf0e8b7997524978f87d21b0772f21820e8f7dd384e). None
- home fragrance: 50 merchants sampled (capped) (merchant_type_assortment, result 2b4409eb9f25015fa4ad19361b6c713f6cfb6dc8303d64e34ff8cccb7d8cd5e2). None
- home fragrance: supply presence from 2025-01-01 to 2026-02-11, 59 weekly points (weekly_market_presence, result 2b4409eb9f25015fa4ad19361b6c713f6cfb6dc8303d64e34ff8cccb7d8cd5e2). None
- Candle Gift Set: keyword 'What candles make the house smell nice?' volume 0, competition index 0.0, server heuristic score 0.0; supply 0 listings (demand_supply_opportunities).
- Candle Gift Set: keyword 'Candles for relaxing night?' volume 0, competition index 0.0, server heuristic score 0.0; supply 1 listings (demand_supply_opportunities).
- Candle Gift Set: keyword 'Best scented candle gift set?' volume 10, competition index 0.0, server heuristic score 5.0; supply 1 listings (demand_supply_opportunities).
- Candle Gift Set: keyword 'How to choose a good candle set?' volume 0, competition index 0.0, server heuristic score 0.0; supply 0 listings (demand_supply_opportunities).
- Candle Gift Set: keyword 'Best smelling candle sets?' volume 0, competition index 0.0, server heuristic score 0.0; supply 0 listings (demand_supply_opportunities).
- Candle Gift Set: keyword 'Do scented candles make rooms smell good?' volume 0, competition index 0.0, server heuristic score 0.0; supply 0 listings (demand_supply_opportunities).
- Candle Gift Set: keyword 'How do I pick a candle gift?' volume 0, competition index 0.0, server heuristic score 0.0; supply 0 listings (demand_supply_opportunities).
- Candle Gift Set: keyword 'Best scented candles for gifting?' volume 0, competition index 0.0, server heuristic score 0.0; supply 34 listings (demand_supply_opportunities).
- Candle Gift Set: keyword 'Which scented candles are the best?' volume 10, competition index 57.0, server heuristic score 0.172414; supply 0 listings (demand_supply_opportunities).
- Candle Gift Set: keyword 'Best way to pick a candle gift?' volume 0, competition index 0.0, server heuristic score 0.0; supply 0 listings (demand_supply_opportunities).
- Candle Gift Set: keyword 'scented candle sets' volume 480, competition index 100.0, server heuristic score 0.015789; supply 300 listings (demand_supply_opportunities).
- Candle Gift Set: keyword 'scented candles gift set' volume 0, competition index 59.0, server heuristic score 0.0; supply 123 listings (demand_supply_opportunities).
- Candle Gift Set: keyword 'scented candles set' volume 0, competition index 100.0, server heuristic score 0.0; supply 300 listings (demand_supply_opportunities).
- Candle Gift Set: keyword 'Pandemic Candles Gift Set' volume 0, competition index 0.0, server heuristic score 0.0; supply 2 listings (demand_supply_opportunities).
- Candle Gift Set: keyword 'Cereal Candle Gift Set' volume 0, competition index 0.0, server heuristic score 0.0; supply 0 listings (demand_supply_opportunities).
- Candle Snuffer: keyword 'Reclaimed Candle Snuffer' volume 0, competition index 0.0, server heuristic score 0.0; supply 0 listings (demand_supply_opportunities).
- Candle Snuffer: keyword 'Sterling Candle Snuffer' volume 50, competition index 95.0, server heuristic score 0.130208; supply 3 listings (demand_supply_opportunities).
- Candle Wick Trimmer: keyword 'are wick trimmers necessary?' volume 0, competition index 0.0, server heuristic score 0.0; supply 0 listings (demand_supply_opportunities).
- Candle Wick Trimmer: keyword 'which candle trimming tool is best?' volume 0, competition index 0.0, server heuristic score 0.0; supply 0 listings (demand_supply_opportunities).
- Candle Wick Trimmer: keyword 'what’s the easiest wick cutter?' volume 0, competition index 0.0, server heuristic score 0.0; supply 0 listings (demand_supply_opportunities).

## Evidence limitations

- Candle Gift Set is a representative subject: not every selected member of its groups returned this product type.
- Candle Snuffer is a representative subject: not every selected member of its groups returned this product type.
- Candle Wick Trimmer is a representative subject: not every selected member of its groups returned this product type.
- Essential Oil Blend is a representative subject: not every selected member of its groups returned this product type.
- Glass Hurricane Candle Holder is a representative subject: not every selected member of its groups returned this product type.
- Linen Spray is a representative subject: not every selected member of its groups returned this product type.
- Matches is a representative subject: not every selected member of its groups returned this product type.
- Pillar Candle is a representative subject: not every selected member of its groups returned this product type.
- Reed Diffuser is a representative subject: not every selected member of its groups returned this product type.
- Room Spray is a representative subject: not every selected member of its groups returned this product type.
- Soy Wax Candle is a representative subject: not every selected member of its groups returned this product type.
- Soy Wax Melts is a representative subject: not every selected member of its groups returned this product type.
- Taper Candles is a representative subject: not every selected member of its groups returned this product type.
- Three Wick Candle is a representative subject: not every selected member of its groups returned this product type.
- Travel Tin Candle is a representative subject: not every selected member of its groups returned this product type.
- Ultrasonic Essential Oil Diffuser is a representative subject: not every selected member of its groups returned this product type.
- Wax Melt Warmer is a representative subject: not every selected member of its groups returned this product type.
- Wooden Wick Candle is a representative subject: not every selected member of its groups returned this product type.
- Candle Gift Set: capped_sample: listing_density sample hit its cap; counts are a bounded sample
- Candle Snuffer: capped_sample: listing_density sample hit its cap; counts are a bounded sample
- Essential Oil Blend: capped_sample: demand_supply_opportunities sample hit its cap; counts are a bounded sample
- Essential Oil Blend: capped_sample: listing_density sample hit its cap; counts are a bounded sample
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
- Three Wick Candle: no_data: market_coverage returned no data; this is not zero competition
- Three Wick Candle: no_data: seller_concentration returned no data; this is not zero competition
- Travel Tin Candle: capped_sample: demand_supply_opportunities sample hit its cap; counts are a bounded sample
- Travel Tin Candle: capped_sample: listing_density sample hit its cap; counts are a bounded sample
- Ultrasonic Essential Oil Diffuser: no_data: market_coverage returned no data; this is not zero competition
- Ultrasonic Essential Oil Diffuser: no_data: seller_concentration returned no data; this is not zero competition
- Wax Melt Warmer: no_data: market_coverage returned no data; this is not zero competition
- Wax Melt Warmer: no_data: seller_concentration returned no data; this is not zero competition
- Wax Melt Warmer: capped_sample: listing_density sample hit its cap; counts are a bounded sample
- Wooden Wick Candle: no_data: market_coverage returned no data; this is not zero competition
- Wooden Wick Candle: no_data: seller_concentration returned no data; this is not zero competition
- Wooden Wick Candle: capped_sample: listing_density sample hit its cap; counts are a bounded sample
- candles: capped_sample: merchant_type_assortment sample hit its cap; counts are a bounded sample
- home fragrance: capped_sample: merchant_type_assortment sample hit its cap; counts are a bounded sample

## Next investigations

- Investigate 'What candles make the house smell nice?' for Candle Gift Set: rests on volume 0 and supply 0 listings; unknowns: the score is a heuristic; supply sample not capped; no price or margin data.
- Investigate 'Candles for relaxing night?' for Candle Gift Set: rests on volume 0 and supply 1 listings; unknowns: the score is a heuristic; supply sample not capped; no price or margin data.
- Investigate 'Best scented candle gift set?' for Candle Gift Set: rests on volume 10 and supply 1 listings; unknowns: the score is a heuristic; supply sample not capped; no price or margin data.
- Investigate 'How to choose a good candle set?' for Candle Gift Set: rests on volume 0 and supply 0 listings; unknowns: the score is a heuristic; supply sample not capped; no price or margin data.
- Investigate 'Best smelling candle sets?' for Candle Gift Set: rests on volume 0 and supply 0 listings; unknowns: the score is a heuristic; supply sample not capped; no price or margin data.
- Check why Glass Hurricane Candle Holder has no tracked data for a section; an untracked subject may be a gap in coverage, not a gap in the market.
