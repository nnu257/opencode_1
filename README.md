# Agentic AI Development Environment on Docker with OpenCode

本プロジェクトは、Docker上でOpenCodeを実行するためのAgentic AI開発環境です。

## プロジェクト概要

AIエージェント（OpenCode）を活用したソフトウェア開発・検証を行うための環境を提供します。
サンプルスクリプトとして、Monte Carlo法を用いた円周率計算プログラム（`test_calc/monte_carlo_pi.py`）などが含まれています。

## Docker環境について

この環境はDockerコンテナ上で動作するように構築されています。開発・検証に必要なツールやランタイムがコンテナ内に統一されており、一貫した環境で安全に作業を進めることができます。

## OpenCodeについて

OpenCodeは、コマンドライン（CLI）環境等で動作するインタラクティブなソフトウェアエンジニアリングAIエージェントです。コードの検索、ファイル操作、コマンド実行などの多彩なツールを通じて、自律的かつ安全に開発タスクをサポートします．

## 利用方法

1. ワークスペース内でタスク仕様書（`harness/specs/` 配下）を確認する。
2. エージェントや手動でタスクを実装・更新する。
3. 検証スクリプト（`bash harness/scripts/verify.sh`）を実行して動作確認を行う。

test todowrite