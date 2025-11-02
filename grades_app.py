grades = {
    "math": [85, 92, 78, 90, 88],
    "english": [88, 76, 95, 82, 91],
    "science": [91, 87, 84, 89, 93],
}


def to_letter_grade(score: int) -> str:
    if not isinstance(score, int):
        raise TypeError("成績は整数である必要があります")
    if score < 0 or score > 100:
        raise ValueError("成績が0-100の範囲外です")
    if score >= 90:
        return "A"
    if score >= 80:
        return "B"
    if score >= 70:
        return "C"
    if score >= 60:
        return "D"
    return "F"


def get_score(subject: str, student_index_1_based: int) -> int:
    subject_key = subject.strip().lower()
    if subject_key not in grades:
        raise KeyError(f"科目が存在しません: {subject}")

    if not isinstance(student_index_1_based, int):
        raise TypeError("学生番号は整数で入力してください")
    if student_index_1_based < 1 or student_index_1_based > len(grades[subject_key]):
        raise IndexError("対象の学生が存在しません (1-5 の範囲で指定)")

    score = grades[subject_key][student_index_1_based - 1]
    # 構造内のデータが範囲外の場合も検出
    if score < 0 or score > 100:
        raise ValueError("成績が0-100の範囲外です")
    return score


def main() -> None:
    try:
        subject = input("科目名を入力してください (math/english/science): ")
        raw_index = input("学生番号を入力してください (1-5): ")

        # 入力検証
        if raw_index.strip() == "":
            raise ValueError("学生番号が未入力です")
        try:
            student_index = int(raw_index)
        except Exception:
            raise TypeError("学生番号は整数で入力してください")

        score = get_score(subject, student_index)
        letter = to_letter_grade(score)

        print(f"科目: {subject.strip().lower()} / 学生番号: {student_index}")
        print(f"点数: {score} / 評価: {letter}")

    except KeyError as e:
        print(f"エラー: {e}")
    except IndexError as e:
        print(f"エラー: {e}")
    except (TypeError, ValueError) as e:
        print(f"入力エラー: {e}")
    except Exception as e:
        print(f"不明なエラーが発生しました: {e}")


if __name__ == "__main__":
    main()


