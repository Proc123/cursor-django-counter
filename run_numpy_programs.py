#!/usr/bin/env python3
"""
NumPy プログラム実行ランナー
"""

import sys
import os

def main():
    """メイン関数"""
    print("🚀 NumPy プログラム実行ランナー")
    print("=" * 50)
    
    programs = {
        "1": {
            "name": "NumPy 基本操作",
            "file": "numpy_basics.py",
            "description": "配列操作、数学演算、可視化の基本"
        },
        "2": {
            "name": "NumPy データ分析",
            "file": "numpy_data_analysis.py",
            "description": "売上、顧客、在庫データの分析と可視化"
        },
        "3": {
            "name": "NumPy 機械学習",
            "file": "numpy_machine_learning.py",
            "description": "分類、回帰、クラスタリングの実装"
        }
    }
    
    print("実行可能なプログラム:")
    print("-" * 30)
    for key, program in programs.items():
        print(f"{key}. {program['name']}")
        print(f"   {program['description']}")
        print()
    
    while True:
        try:
            choice = input("実行したいプログラムの番号を入力してください (1-3, qで終了): ").strip()
            
            if choice.lower() == 'q':
                print("プログラムを終了します。")
                break
            
            if choice in programs:
                program = programs[choice]
                print(f"\n🎯 {program['name']} を実行します...")
                print("=" * 50)
                
                # ファイルの存在確認
                if not os.path.exists(program['file']):
                    print(f"❌ エラー: {program['file']} が見つかりません。")
                    continue
                
                # プログラム実行
                try:
                    exec(open(program['file']).read())
                    print(f"\n✅ {program['name']} の実行が完了しました！")
                except Exception as e:
                    print(f"❌ 実行中にエラーが発生しました: {e}")
                    print("必要なライブラリがインストールされているか確認してください。")
                
                print("\n" + "=" * 50)
                
            else:
                print("❌ 無効な選択です。1-3の数字を入力してください。")
                
        except KeyboardInterrupt:
            print("\n\nプログラムが中断されました。")
            break
        except Exception as e:
            print(f"❌ 予期しないエラーが発生しました: {e}")
    
    print("\n👋 お疲れさまでした！")

if __name__ == "__main__":
    main()




