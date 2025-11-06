#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
PokeAnalyzer-gen6 - Pokemon Battle Data Viewer

ポケモンの名前を入力すると、以下の情報を表示するGUIアプリケーション:
- タイプと特性
- 種族値
- 素早さ実数値（最速・準速・無補正無振り）
- タイプ相性（4倍弱点、2倍弱点、耐性、無効）

対応世代: 第6世代（ポケモンX・Y / オメガルビー・アルファサファイア）
最終図鑑No: 719 ディアンシー

必要なファイル:
- pData.xml: ポケモンの基本データ（名前、タイプ、種族値、特性）
- Types.xml: タイプ相性データ

Author: Original JavaFX version by YoyogiPinball (2015)
        Python port by YoyogiPinball (2025)
License: MIT
"""

import tkinter as tk
from tkinter import ttk
import xml.etree.ElementTree as ET
import os


class PokemonChecker:
    """
    ポケモン対戦データビューアのメインクラス
    
    このクラスはGUIの構築、データの読み込み、
    ポケモン情報の表示を担当します。
    """
    
    def __init__(self, root):
        """
        初期化メソッド
        
        Args:
            root (tk.Tk): Tkinterのルートウィンドウ
        """
        self.root = root
        self.root.title("PokeAnalyzer-gen6 - Pokemon Battle Data Viewer")
        self.root.geometry("650x500")
        self.root.resizable(False, False)  # ウィンドウサイズ固定
        
        # データ格納用の辞書
        self.pokemon_data = {}  # ポケモンの基本データ {名前: {種族値, タイプ, 特性, ...}}
        self.type_data = {}     # タイプ相性データ {タイプ名: {相手タイプ: 倍率}}
        self.current_number = "0"  # 現在表示中のポケモンの図鑑番号
        
        # 実行ファイルのあるディレクトリを取得
        # これにより、どこから実行してもXMLファイルを正しく読み込める
        self.base_path = os.path.dirname(os.path.abspath(__file__))
        
        # データ読み込み（XMLファイルからポケモンデータとタイプ相性を読み込む）
        self.load_pokemon_data()
        self.load_type_data()
        
        # UI構築（ウィジェットを配置）
        self.create_widgets()
        
    def load_pokemon_data(self):
        """
        pData.xmlからポケモンの基本データを読み込む
        
        読み込むデータ:
        - 図鑑番号
        - ポケモン名
        - タイプ（第1、第2）
        - 種族値（H, A, B, C, D, S）
        - 特性（通常特性1, 2、夢特性）
        
        XMLファイルの探索順:
        1. data/pData.xml
        2. pData.xml (実行ファイルと同じディレクトリ)
        3. pData.xml (カレントディレクトリ)
        """
        try:
            # 複数のパスを試行（どこに置いても動くように）
            possible_paths = [
                os.path.join(self.base_path, "data", "pData.xml"),
                os.path.join(self.base_path, "pData.xml"),
                "pData.xml"
            ]
            
            xml_path = None
            for path in possible_paths:
                if os.path.exists(path):
                    xml_path = path
                    print(f"pData.xmlを読み込み: {path}")
                    break
            
            if not xml_path:
                print("警告: pData.xmlが見つかりません")
                return
            
            # XMLファイルをパースして、ElementTreeオブジェクトを取得
            tree = ET.parse(xml_path)
            root = tree.getroot()
            
            print(f"ルートタグ: {root.tag}")
            pokemon_list = root.findall('Pokemon')
            print(f"ポケモン要素数: {len(pokemon_list)}")
            
            # 全ポケモンを1匹ずつ読み込む
            for pokemon in pokemon_list:
                # ポケモン名を取得（<Name>または<n>タグから）
                name_elem = pokemon.find('Name')
                if name_elem is None:
                    name_elem = pokemon.find('n')  # 別の命名規則に対応
                
                if name_elem is None or name_elem.text is None:
                    continue  # 名前がない場合はスキップ
                
                name = name_elem.text
                number = pokemon.find('Number').text
                
                # 各セクションの要素を取得
                types = pokemon.find('Types')          # タイプ情報
                individuals = pokemon.find('Individuals')  # 種族値
                skills = pokemon.find('Skills')        # 特性
                
                # データを辞書形式で格納
                # キー: ポケモン名、値: 各種データを含む辞書
                self.pokemon_data[name] = {
                    'Number': number,
                    'TypeFirst': types.find('TypeFirst').text,
                    'TypeSecond': types.find('TypeSecond').text,
                    'HP': individuals.find('HP').text,
                    'A': individuals.find('A').text,
                    'B': individuals.find('B').text,
                    'C': individuals.find('C').text,
                    'D': individuals.find('D').text,
                    'S': individuals.find('S').text,
                    # 特性が空欄の場合は空文字列を格納
                    'SkillFirst': skills.find('SkillFirst').text or "",
                    'SkillSecond': skills.find('SkillSecond').text or "",
                    'SkillDream': skills.find('SkillDream').text or ""
                }
            
            print(f"ポケモンデータ読み込み完了: {len(self.pokemon_data)}匹")
            
        except Exception as e:
            print(f"ポケモンデータ読み込みエラー: {e}")
            import traceback
            traceback.print_exc()
    
    def load_type_data(self):
        """
        Types.xmlからタイプ相性データを読み込む
        
        タイプ相性の倍率:
        - 2.0: 効果はばつぐん
        - 1.0: 通常ダメージ
        - 0.5: 効果はいまひとつ
        - 0.0: 効果がない
        
        データ構造:
        type_data[防御側タイプ][攻撃側タイプ] = ダメージ倍率
        
        例:
        type_data["ほのお"]["みず"] = 2.0  # ほのおタイプはみず技が弱点
        """
        try:
            # 複数のパスを試行
            possible_paths = [
                os.path.join(self.base_path, "data", "Types.xml"),
                os.path.join(self.base_path, "Types.xml"),
                "Types.xml"
            ]
            
            xml_path = None
            for path in possible_paths:
                if os.path.exists(path):
                    xml_path = path
                    print(f"Types.xmlを読み込み: {path}")
                    break
            
            if not xml_path:
                print("警告: Types.xmlが見つかりません")
                return
            
            tree = ET.parse(xml_path)
            root = tree.getroot()
            
            # 各タイプの相性情報を読み込む
            for type_info in root.findall('TypeInfo'):
                type_name = type_info.find('TypeName').text
                affinity = type_info.find('Affinity')
                
                # タイプ相性を辞書に格納
                self.type_data[type_name] = {}
                for type_elem in affinity:
                    # 各攻撃タイプに対するダメージ倍率を格納
                    self.type_data[type_name][type_elem.tag] = float(type_elem.text)
            
            print(f"タイプ相性データ読み込み完了: {len(self.type_data)}タイプ")
            
        except Exception as e:
            print(f"タイプ相性データ読み込みエラー: {e}")
            import traceback
            traceback.print_exc()
    
    def create_widgets(self):
        """
        UIウィジェットを作成・配置する
        
        レイアウト構成:
        1. 入力欄（テキストボックス）
        2. 基本情報エリア（タイプ、特性）
        3. 種族値エリア（H, A, B, C, D, S + 素早さ実数値）
        4. タイプ相性エリア（弱点・耐性・無効）
        """
        
        # ========================================
        # 1. 入力欄
        # ========================================
        input_frame = tk.Frame(self.root)
        input_frame.pack(pady=10)
        
        tk.Label(input_frame, text="ポケモン名:", font=("", 12)).pack(side=tk.LEFT, padx=5)
        
        # テキスト入力欄
        # KeyReleaseイベントで入力内容が変わるたびにon_text_changeを呼び出す
        self.entry = tk.Entry(input_frame, font=("", 14), width=20)
        self.entry.pack(side=tk.LEFT, padx=5)
        self.entry.bind('<KeyRelease>', self.on_text_change)
        
        # ========================================
        # 2. タイプ・特性表示エリア
        # ========================================
        info_frame = tk.LabelFrame(self.root, text="基本情報", font=("", 10))
        info_frame.pack(padx=10, pady=5, fill=tk.X)
        
        # グリッドレイアウトで5列表示
        grid_frame = tk.Frame(info_frame)
        grid_frame.pack(padx=5, pady=5)
        
        labels = ["タイプ1", "タイプ2", "特性1", "特性2", "夢特性"]
        self.info_labels = {}  # 各項目の値を表示するラベルを格納
        
        for i, label in enumerate(labels):
            # ヘッダー行（項目名）
            tk.Label(grid_frame, text=label, font=("", 10, "bold")).grid(
                row=0, column=i, padx=5, pady=2
            )
            # 値表示行（データが入る部分）
            value_label = tk.Label(grid_frame, text="-", font=("", 10), width=12)
            value_label.grid(row=1, column=i, padx=5, pady=2)
            self.info_labels[label] = value_label
        
        # ========================================
        # 3. 種族値表示エリア
        # ========================================
        stats_frame = tk.LabelFrame(self.root, text="種族値", font=("", 10))
        stats_frame.pack(padx=10, pady=5, fill=tk.X)
        
        # 3-1. 種族値（H, A, B, C, D, S）
        stats_grid = tk.Frame(stats_frame)
        stats_grid.pack(padx=5, pady=5)
        
        stats_labels = ["H", "A", "B", "C", "D", "S"]
        self.stats_labels = {}
        
        for i, label in enumerate(stats_labels):
            tk.Label(stats_grid, text=label, font=("", 10, "bold")).grid(
                row=0, column=i, padx=10, pady=2
            )
            value_label = tk.Label(stats_grid, text="-", font=("", 12), width=5)
            value_label.grid(row=1, column=i, padx=10, pady=2)
            self.stats_labels[label] = value_label
        
        # 3-2. 素早さ実数値表示
        # レベル50、個体値・努力値に応じた実際の素早さの値
        speed_frame = tk.Frame(stats_frame)
        speed_frame.pack(padx=5, pady=5)
        
        speed_labels = ["最速", "準速", "無補正無振り"]
        self.speed_labels = {}
        
        for i, label in enumerate(speed_labels):
            tk.Label(speed_frame, text=label, font=("", 9)).grid(
                row=0, column=i, padx=10, pady=2
            )
            value_label = tk.Label(speed_frame, text="-", font=("", 10), width=10)
            value_label.grid(row=1, column=i, padx=10, pady=2)
            self.speed_labels[label] = value_label
        
        # ========================================
        # 4. タイプ相性表示エリア
        # ========================================
        affinity_frame = tk.LabelFrame(self.root, text="タイプ相性", font=("", 10))
        affinity_frame.pack(padx=10, pady=5, fill=tk.BOTH, expand=True)
        
        # スクロール可能なキャンバスを作成
        # （タイプが多い場合に備えて）
        canvas = tk.Canvas(affinity_frame, height=150)
        scrollbar = tk.Scrollbar(affinity_frame, orient="vertical", command=canvas.yview)
        self.affinity_display_frame = tk.Frame(canvas)
        
        # キャンバスのスクロール領域を動的に設定
        self.affinity_display_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        canvas.create_window((0, 0), window=self.affinity_display_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        canvas.pack(side="left", fill="both", expand=True, padx=5, pady=5)
        scrollbar.pack(side="right", fill="y")
        
        # タイプ相性のラベルを作成
        # x4（4倍弱点）、x2（2倍弱点）、x0.5（半減）、x0.25（1/4）、x0（無効）
        self.affinity_labels = {
            "x4": tk.Label(self.affinity_display_frame, text="4倍弱点: なし", font=("", 10), anchor="w"),
            "x2": tk.Label(self.affinity_display_frame, text="2倍弱点: なし", font=("", 10), anchor="w"),
            "x0.5": tk.Label(self.affinity_display_frame, text="1/2耐性: なし", font=("", 10), anchor="w"),
            "x0.25": tk.Label(self.affinity_display_frame, text="1/4耐性: なし", font=("", 10), anchor="w"),
            "x0": tk.Label(self.affinity_display_frame, text="無効: なし", font=("", 10), anchor="w")
        }
        
        for i, (key, label) in enumerate(self.affinity_labels.items()):
            label.pack(fill=tk.X, padx=10, pady=2)
    
    def on_text_change(self, event=None):
        """
        テキスト入力欄の内容が変更された時の処理
        
        入力されたポケモン名が辞書に存在する場合、
        そのポケモンの情報を表示する。
        存在しない場合は表示をクリアする。
        
        Args:
            event: Tkinterのイベントオブジェクト（使用しない）
        """
        pokemon_name = self.entry.get()
        
        if pokemon_name in self.pokemon_data:
            # ポケモンが見つかった場合、情報を表示
            self.update_display(pokemon_name)
        else:
            # ポケモンが見つからない場合、表示をクリア
            self.clear_display()
    
    def update_display(self, pokemon_name):
        """
        指定されたポケモンの情報を画面に表示する
        
        表示内容:
        1. 基本情報（タイプ、特性）
        2. 種族値
        3. 素早さ実数値
        4. タイプ相性
        
        Args:
            pokemon_name (str): 表示するポケモンの名前
        """
        data = self.pokemon_data[pokemon_name]
        
        # ========================================
        # 1. 基本情報更新
        # ========================================
        self.info_labels["タイプ1"].config(text=data['TypeFirst'])
        
        # タイプ2が存在しない、またはタイプ1と同じ場合は"-"表示
        type_second = data['TypeSecond']
        if type_second == data['TypeFirst']:
            type_second = "-"
        self.info_labels["タイプ2"].config(text=type_second)
        
        # 特性（空欄の場合は"-"表示）
        self.info_labels["特性1"].config(text=data['SkillFirst'] or "-")
        self.info_labels["特性2"].config(text=data['SkillSecond'] or "-")
        self.info_labels["夢特性"].config(text=data['SkillDream'] or "-")
        
        # ========================================
        # 2. 種族値更新
        # ========================================
        self.stats_labels["H"].config(text=data['HP'])
        self.stats_labels["A"].config(text=data['A'])
        self.stats_labels["B"].config(text=data['B'])
        self.stats_labels["C"].config(text=data['C'])
        self.stats_labels["D"].config(text=data['D'])
        self.stats_labels["S"].config(text=data['S'])
        
        # ========================================
        # 3. 素早さ実数値計算
        # ========================================
        # ポケモンの素早さ実数値の計算式（レベル50時）:
        # ((種族値×2 + 個体値 + 努力値÷4) × 50 ÷ 100 + 5) × 性格補正
        # 
        # 最速: 個体値31, 努力値252, 性格補正1.1（ようき、おくびょうなど）
        # 準速: 個体値31, 努力値252, 性格補正1.0
        # 無補正無振り: 個体値31, 努力値0, 性格補正1.0
        
        base_speed = int(data['S'])
        
        # 最速（性格補正あり）
        max_speed = int((base_speed * 2 + 31 + 252/4) * 1.1)
        
        # 準速（性格補正なし）
        quasi_max = int((base_speed * 2 + 31 + 252/4))
        
        # 無補正無振り
        no_bonus = int((base_speed * 2 + 100))
        
        self.speed_labels["最速"].config(text=str(max_speed))
        self.speed_labels["準速"].config(text=str(quasi_max))
        self.speed_labels["無補正無振り"].config(text=str(no_bonus))
        
        # ========================================
        # 4. タイプ相性計算
        # ========================================
        self.calculate_affinity(data['TypeFirst'], type_second if type_second != "-" else None)
        
        # 現在表示中のポケモン番号を更新
        self.current_number = data['Number']
    
    def clear_display(self):
        """
        画面の表示内容をすべてクリアする
        
        ポケモンが見つからない場合や、
        入力欄が空になった場合に呼び出される。
        """
        # 基本情報をクリア
        for label in self.info_labels.values():
            label.config(text="-")
        
        # 種族値をクリア
        for label in self.stats_labels.values():
            label.config(text="-")
        
        # 素早さ実数値をクリア
        for label in self.speed_labels.values():
            label.config(text="-")
        
        # タイプ相性をクリア
        for key in self.affinity_labels:
            self.affinity_labels[key].config(text=f"{self.get_affinity_name(key)}: なし")
    
    def get_affinity_name(self, key):
        """
        タイプ相性のキーから表示用の名称を取得
        
        Args:
            key (str): 相性キー（"x4", "x2", "x0.5", "x0.25", "x0"）
        
        Returns:
            str: 表示用の名称（"4倍弱点", "2倍弱点", など）
        """
        names = {
            "x4": "4倍弱点",
            "x2": "2倍弱点",
            "x0.5": "1/2耐性",
            "x0.25": "1/4耐性",
            "x0": "無効"
        }
        return names.get(key, key)
    
    def calculate_affinity(self, type_first, type_second=None):
        """
        タイプ相性を計算して表示する
        
        タイプ1とタイプ2（存在する場合）の相性を掛け合わせて、
        最終的なタイプ相性を算出する。
        
        計算例:
        - くさ/どくタイプ（フシギバナなど）
          - ほのお技: くさ(2.0) × どく(1.0) = 2.0（2倍弱点）
          - エスパー技: くさ(1.0) × どく(0.5) = 0.5（半減）
          - じめん技: くさ(0.5) × どく(2.0) = 1.0（等倍）
        
        Args:
            type_first (str): タイプ1
            type_second (str, optional): タイプ2（存在しない場合はNone）
        """
        # タイプ相性データが読み込まれていない場合は何もしない
        if not self.type_data or type_first not in self.type_data:
            return
        
        # 全18タイプのリスト
        type_list = ["ノーマル", "ほのお", "みず", "でんき", "くさ", "こおり", "かくとう", "どく", "じめん",
                     "ひこう", "エスパー", "むし", "いわ", "ゴースト", "ドラゴン", "あく", "はがね", "フェアリー"]
        
        # 相性ごとにタイプを分類する辞書
        affinity_result = {
            "x4": [],      # 4倍弱点
            "x2": [],      # 2倍弱点
            "x0.5": [],    # 半減（1/2）
            "x0.25": [],   # 1/4耐性
            "x0": []       # 無効
        }
        
        # 各攻撃タイプに対する相性を計算
        for attack_type in type_list:
            # タイプ1に対する相性倍率
            eff1 = self.type_data[type_first].get(attack_type, 1.0)
            
            # タイプ2に対する相性倍率（存在する場合）
            eff2 = 1.0
            if type_second and type_second in self.type_data:
                eff2 = self.type_data[type_second].get(attack_type, 1.0)
            
            # 合計倍率（タイプ1の倍率 × タイプ2の倍率）
            total = eff1 * eff2
            
            # 倍率に応じて分類
            if total == 4.0:
                affinity_result["x4"].append(attack_type)
            elif total == 2.0:
                affinity_result["x2"].append(attack_type)
            elif total == 0.5:
                affinity_result["x0.5"].append(attack_type)
            elif total == 0.25:
                affinity_result["x0.25"].append(attack_type)
            elif total == 0.0:
                affinity_result["x0"].append(attack_type)
            # total == 1.0（等倍）の場合は何もしない
        
        # ========================================
        # 表示更新
        # ========================================
        for key, types in affinity_result.items():
            if types:
                # タイプが存在する場合、カンマ区切りで表示
                text = f"{self.get_affinity_name(key)}: {', '.join(types)}"
            else:
                # タイプが存在しない場合、"なし"と表示
                text = f"{self.get_affinity_name(key)}: なし"
            
            self.affinity_labels[key].config(text=text)


def main():
    """
    アプリケーションのエントリーポイント
    
    Tkinterのルートウィンドウを作成し、
    PokemonCheckerクラスのインスタンスを生成してメインループを開始する。
    """
    root = tk.Tk()
    app = PokemonChecker(root)
    root.mainloop()


if __name__ == "__main__":
    # このスクリプトが直接実行された場合のみmain()を呼び出す
    # モジュールとしてインポートされた場合は実行されない
    main()
