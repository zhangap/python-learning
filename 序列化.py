import json

d = dict(name='Bob', age=20, score=90)

print(d['name'], d['age'], d['score'])

s = json.dumps(d)
print(s)

result = json.loads(s)
print(result['name'], result['age'], result['score'])


# 对class进行序列化
class Student(object):
    def __init__(self, name, age, score):
        self.name = name
        self.age = age
        self.score = score


def student2dict(std):
    return {
        'name': std.name,
        'age': std.age,
        'score': std.score
    }


s = Student('Bob', 20, 90)
print(json.dumps(s, default=student2dict, indent=4))
# print(json.dumps(s, default=lambda o: o.__dict__))
