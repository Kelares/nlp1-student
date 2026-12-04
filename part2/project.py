import gensim.downloader as api
for name in ["glove-wiki-gigaword-50", "glove-twitter-50", "glove-twitter-200",
             "fasttext-wiki-news-subwords-300", "conceptnet-numberbatch-17-06-300"]:
    print(name); api.load(name)          # cached in ~/gensim-data