from breathmap.data.splits import subject_level_split

def test_subjects_do_not_leak():
    subjects = ["a"]*4 + ["b"]*3 + ["c"]*5 + ["d"]*2 + ["e"]*3
    train, test = subject_level_split(subjects, test_size=0.4)
    assert {subjects[i] for i in train}.isdisjoint({subjects[i] for i in test})
