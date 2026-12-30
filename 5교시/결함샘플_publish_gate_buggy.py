"""5교시 PR 코드 리뷰 훈련용 의도적 결함 샘플 (Harbor Publish Gate)."""



def check_public_leak_buggy(doc_text, internal_keywords):
    lines = doc_text.splitlines()
    leaked = []

    for line in lines:
        for kw in internal_keywords:
            for other in lines:
                if kw in line and line == other and kw not in leaked:
                    leaked.append(kw)
    return leaked
