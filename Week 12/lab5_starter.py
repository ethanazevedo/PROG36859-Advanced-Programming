# Note: Do NOT modify any provided code

# import
import json 
from dataclasses import dataclass

# TODO: data class Comment

@dataclass 
class Comment:
    postId: int
    id: int
    name: str
    email: str
    body: str


# File name
json_file = 'comments.json'

def parse_json():
    # TODO

    with open(json_file, 'r') as file:
        comments_dict = json.load(file)

    comments_list = []
    for data in comments_dict:
        comment = Comment(data['postId'], data['id'], 
                      data['name'], data['email'], data['body'])
        comments_list.append(comment)

    #Print the first, the last, and the middle comments in the list.

    if comments_list: 
        print(comments_list[0]) 
        print(comments_list[-1]) 
        print(comments_list[len(comments_list) // 2])

    #Create a dictionary of counters to count the numbers of the emails from different top-level domains. Print the dictionary.

    domain_counts = {}
    for c in comments_list:
        dot_d = c.email.rfind('.')
        if dot_d != -1:
            domain = c.email[dot_d:]
            if domain in domain_counts:
                domain_counts[domain] += 1
            else:
                domain_counts[domain] = 1

    print(domain_counts)





if __name__ == '__main__':
    parse_json()

