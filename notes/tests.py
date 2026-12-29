from django.test import TestCase

from .models import Note


class NotesTests(TestCase):
    def test_index_page(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)

    def test_add_note(self):
        self.client.post("/", {"text": "Перша нотатка"})
        self.assertEqual(Note.objects.count(), 1)
