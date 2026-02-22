import requests


class NotesApi:
    def __init__(self, base_url: str):
        self.base_url = base_url.rstrip("/")

    def create_note(self, payload: dict):
        return requests.post(f"{self.base_url}/notes", json=payload)

    def get_notes(self):
        return requests.get(f"{self.base_url}/notes")

    def get_note(self, note_id: int):
        return requests.get(f"{self.base_url}/notes/{note_id}")

    def update_note(self, note_id: int, payload: dict):
        return requests.put(f"{self.base_url}/notes/{note_id}", json=payload)

    def delete_note(self, note_id: int):
        return requests.delete(f"{self.base_url}/notes/{note_id}")