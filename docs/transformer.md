# Transformer

Transformerは2017年の論文「Attention Is All You Need」で提案されたNeural Networkアーキテクチャ。
RNNやLSTMのように系列を逐次処理せず、Self-Attention機構により系列全体を並列に処理できる点が特徴。

## Self-Attention
入力トークンそれぞれについて、他の全トークンとの関連度（Attention重み）を計算し、
重要な情報に重みを付けて集約する仕組み。Query, Key, Valueの3つのベクトルを用いて計算する。

## Embedding
単語やトークンを固定長の実数ベクトルに変換する処理。意味的に近い単語は
ベクトル空間上で近い位置に配置される。Transformerの入力層で使用される。

## Encoder-Decoder構造
オリジナルのTransformerはEncoderとDecoderから構成される。GPT系はDecoder-onlyモデル。

## 生成AIとの関係
現在の主要な生成AI（GPT, Claude, Gemini, Llama等）は、いずれもTransformerをベースにした
大規模言語モデル（LLM）である。Pre-Training（大規模データでの事前学習）と
Fine-Tuning（用途に応じた追加学習）の2段階で構築されることが多い。
