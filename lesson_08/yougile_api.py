import requests


class YouGileApi:
    def __init__(self, url, token):
        self.url = url.rstrip('/') + '/'
        self.headers = {
            'Content-Type': 'application/json',
            'Authorization': f'Bearer {token}'
        }

    def create_project(self, title):
        return requests.post(
            self.url + 'api-v2/projects',
            json={"title": title},
            headers=self.headers
        )

    def get_project_by_id(self, project_id):
        return requests.get(
            self.url + f'api-v2/projects/{project_id}',
            headers=self.headers
        )

    def update_project(self, project_id, new_title):
        return requests.put(
            self.url + f'api-v2/projects/{project_id}',
            json={"title": new_title},
            headers=self.headers
        )
