# python_projects

A collection of small Python scripts: data analysis, machine learning, web scraping and a tkinter demo.

## How to run

Install only what the script you want needs:

```
pip install pandas numpy matplotlib scikit-learn requests beautifulsoup4 statsmodels
pip install tensorflow-cpu keras     # only for keras_cnn_example.py
pip install scrapy                   # only for spider.py
```

Commands below were run in a sandbox with Python 3.13. Plots were drawn with `MPLBACKEND=Agg`, so no windows open there. On a desktop, the plot windows open normally.

| Script | Command | Needs | Notes |
|---|---|---|---|
| `MLStocks.py` | `python3 MLStocks.py` | none | Offline (scikit-learn digits dataset). Prints `1797` and `Prediction: [9]`. |
| `Moneyball/moneyball.py` | `cd Moneyball && python3 moneyball.py` | `baseball.csv` (in the folder) | Clusters teams on RS, RA, OBP, SLG and BA. Prints the table, the mean wins and silhouette scores for k = 2 to 10. Press Enter at the end. |
| `StocksProject/stocks.py` | `cd StocksProject && python3 stocks.py` | `data_csv.csv` (in the folder) | Plots the S&P 500 from 2010. Press Enter at the end. |
| `RandomStateGen.py` | `python3 RandomStateGen.py` | a display, tkinter | Opens a small GUI. Verified under Xvfb with Python 3.12. |
| `keras_cnn_example.py` | `python3 keras_cnn_example.py` | internet on first run (MNIST download), TensorFlow, Keras | Trains a small CNN for 10 epochs. Verified with TensorFlow 2.22 and Keras 3.16 using random stand-in data, not the real MNIST download. |
| `Gs.py` | `python3 Gs.py` | internet (downloads iris.csv from GitHub) | Compares six classifiers on iris. Verified offline with scikit-learn's bundled iris data. |
| `cnn_keras.py` | `python3 cnn_keras.py` | internet (same download as Gs.py) | Identical copy of `Gs.py`. It is not a CNN. |
| `crawler.py` | `python3 crawler.py` | internet, requests, beautifulsoup4 | Not run against the live site. The selector `find_all("Clean Carfax")` looks for a tag with that name, so it is probably not what was intended. Check it against the page. |
| `spider.py` | `scrapy runspider spider.py` | internet, scrapy | Crawls blog.scrapinghub.com. `python3 spider.py` only prints `blogspider` (checked with a stub scrapy module). The crawl itself was not run. |
| `regressionmodelex.py` | `python3 regressionmodelex.py` | internet (statsmodels downloads the Guerry dataset) | Prints an OLS summary. Not run. |

## Notes

- Scripts that call `input()` wait for a line on stdin.
- Scripts that fetch data from the internet were not run live from the sandbox. Their logic was checked offline with the download replaced by local data.
