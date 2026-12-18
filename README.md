# Adaptive Portfolio Overlay Demo

An offline exercise for an invented equity book and a futures overlay. The fixture in `overlay_demo.py` contains synthetic positions, prices, margin terms and equal-probability stress shocks. The rules use a position cap, a no-trade band and a requirement to reserve margin before accepting a rebalance.

```sh
python3 overlay_demo.py
python3 -m unittest -v
```

The fixture proposes a short of three futures contracts at tick 1. The target clears the position cap and no-trade band, and the synthetic fill takes place at tick 2. Three fees of 125 cents reduce cash from 200,000 to 199,625 cents. Of that remaining cash, 7,200 cents is reserved as collateral for the open futures position.

The scenario Expected Shortfall is 8,250 cents, the mean of the two worst post-fill losses (10,000 and 6,500 cents) across four equally weighted synthetic equity and futures shocks. It illustrates tail-loss arithmetic on the chosen stress grid. The checks exercise the time boundary, a no-trade case and rejection when collateral is insufficient.

The [SMLT team study](https://zabor-crypto.github.io/smlt-pif-research-site/en.html) describes the separate academic project. This example uses original code and invented inputs. Market evaluation, the academic study's results and broker integration are outside its scope.

No license has been specified for this repository.
