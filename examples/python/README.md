# Python script library

Small scripts for the Reach Dog API. Each one asks for one field, or for a group of fields that answer one business question, and comes with the saved output of a real run.

## Set up

```
cd examples/python
pip install -r requirements.txt
```

Put `TITLE_API_KEY=your_key` in a `.env` file at the repo root. Get a key at https://platform.reach.dog/keys

## One field at a time

```
python parameters/missing_attributes.py "Beeswax Taper Candles Set of 4 Natural"
```

| Script | What you get | Sample |
|---|---|---|
| [missing_attributes.py](parameters/missing_attributes.py) | Facts a shopper would want that the title leaves out | [sample](samples/parameters/missing_attributes.json) |

## Groups of fields

```
python groups/catalog_cleanup.py --csv my-catalog.csv --limit 20
```

| Script | What you get | Fields | Sample |
|---|---|---|---|
| [catalog_cleanup.py](groups/catalog_cleanup.py) | A CSV to-do list for your catalog team | `product_type`, `brand`, `attributes`, `variant_dimensions`, `missing_attributes` | [sample](samples/groups/catalog_cleanup.json) |

## About the samples

The products come from Hearth and Wick, a made-up candle shop in [workflows/demo](../../workflows/demo). The answers are real API responses, saved without edits along with the request that produced them. Your results can differ between runs because some fields are written by a model. Pass `--save-sample` to record your own run.

## First steps

[quickstart.py](quickstart.py), [keyword_demand.py](keyword_demand.py) and [handling_boundaries.py](handling_boundaries.py) show a first call, keyword figures and error handling.

Check the library without calling the API:

```
python -m unittest discover tests
```
