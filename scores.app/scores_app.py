# 複数クラスの成績データ
classes = {
    "1年A組": {"佐藤": 85, "鈴木": 92, "高橋": 78},
    "1年B組": {"田中": 88, "渡辺": 76, "山本": 90, "中村": 85},
    "1年C組": {"伊藤": 80, "山田": 83},
}


def class_scores_generator(class_name, scores_dict):
    """
    1クラス分の成績処理を行いながら、個々の点数を yield するジェネレータ
    """
    print(f"{class_name}の成績処理を開始します")
    total = 0
    count = 0

    for student, score in scores_dict.items():
        print(f"{student}: {score}")
        total += score
        count += 1
        # 各生徒の点数を外側に渡す
        yield score

    class_avg = total / count if count else 0
    print(f"{class_name}の平均点: {class_avg:.2f}点\n")


def all_scores_generator(classes_dict):
    """
    全クラス分の点数を、クラスごとのジェネレータからまとめて yield する
    """
    for class_name, scores_dict in classes_dict.items():
        # 各クラスのジェネレータから「まとめて」受け流す
        yield from class_scores_generator(class_name, scores_dict)


def main():
    total = 0
    count = 0

    # すべての点数をジェネレータ経由で受け取る
    for score in all_scores_generator(classes):
        total += score
        count += 1

    school_avg = total / count if count else 0
    print(f"学校全体の平均点: {school_avg:.2f}点")


if __name__ == "__main__":
    main()