import pandas as pd
import re

data = {
    'user_id': [1, 2, 3, 4, 5, 6, 7],
    'name': ['Winston', 'Jonathan', 'Annabelle', 'Sally', 'Marwan', 'David', 'Shapiro'],
    'mail': ['winston@leetcode.com', 'jonathanisgreat', 'bella-@leetcode.com', 'sally.come@leetcode.com',
             'quarz#2020@leetcode.com', 'david69@gmail.com', '.shapo@leetcode.com']
}

users = pd.DataFrame(data)
print(users)
df=users

# df = users.loc[
#     users['mail'].apply(lambda x: re.match(r'^w.+"@leetcode.com"', x) if re.match(r'^w.+"@leetcode.com"', x) else None)]
# df = users['mail'].apply(lambda x: re.search(r'^[\w\.-]+@leetcode\.com$', x))


df['nem_email'] = df['mail'].str.extract(r'(^[a-zA-Z][a-zA-Z0-9_.-]*@leetcode\.com$)')
print(df)

