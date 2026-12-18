# Adaptive Portfolio Overlay Demo

An offline exercise for an invented equity book and a futures overlay. The fixture in `overlay_demo.py` contains synthetic positions, prices, margin terms and equal-probability stress shocks. The rules use a position cap, a no-trade band and a requirement to reserve margin before accepting a rebalance.

```sh
python3 overlay_demo.py
python3 -m unittest -v
```

The example makes a decision at one tick and applies costs to a fill at a later tick. It reports cash and reserved margin separately, then estimates scenario Expected Shortfall as the average of the specified number of worst losses. The checks exercise the time boundary, a no-trade case and rejection when collateral is insufficient.

The [SMLT team study](https://zabor-crypto.github.io/smlt-pif-research-site/en.html) describes a distinct academic project. This example uses original code and invented inputs. Market evaluation, the academic study's results and broker integration are outside its scope.
