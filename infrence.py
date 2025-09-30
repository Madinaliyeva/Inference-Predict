import pickle

model =pickle.load(open('my_data.pkl','rb'))


def inf(user_prompt):
    print(user_prompt)
    pred = model.predict([user_prompt])
    print(pred)
    return pred

sample_user_data = [2000, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 197.0, 4.017766497461929]

print(inf(sample_user_data))