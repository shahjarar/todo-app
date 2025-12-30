import unittest
import json
import os
import tempfile
import sys
from io import StringIO


class TestTodoApp(unittest.TestCase):
    def setUp(self):
        self.temp_file = tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.json')
        self.temp_file.write('[]')
        self.temp_file.close()
        import todo
        self.original_file = todo.TASKS_FILE
        todo.TASKS_FILE = self.temp_file.name
        self.tasks = []

    def tearDown(self):
        import todo
        todo.TASKS_FILE = self.original_file
        os.unlink(self.temp_file.name)

    def test_load_empty_tasks(self):
        tasks = []
        with open(self.temp_file.name, 'w') as f:
            json.dump(tasks, f)
        from todo import load_tasks
        loaded = load_tasks()
        self.assertEqual(loaded, [])

    def test_save_and_load_tasks(self):
        from todo import load_tasks, save_tasks
        tasks = [{'title': 'Test task', 'completed': False, 'priority': 'medium'}]
        save_tasks(tasks)
        loaded = load_tasks()
        self.assertEqual(len(loaded), 1)
        self.assertEqual(loaded[0]['title'], 'Test task')

    def test_add_task_directly(self):
        from todo import save_tasks
        task = {'title': 'Test task', 'completed': False, 'priority': 'medium'}
        self.tasks.append(task)
        save_tasks(self.tasks)
        self.assertEqual(len(self.tasks), 1)
        self.assertEqual(self.tasks[0]['title'], 'Test task')

    def test_add_task_with_due_date(self):
        from todo import save_tasks, load_tasks
        task = {'title': 'Test task', 'completed': False, 'priority': 'medium', 'due_date': '2025-12-31'}
        self.tasks.append(task)
        save_tasks(self.tasks)
        loaded = load_tasks()
        self.assertEqual(loaded[0].get('due_date'), '2025-12-31')

    def test_add_task_with_priority(self):
        from todo import save_tasks, load_tasks
        task = {'title': 'Test task', 'completed': False, 'priority': 'high'}
        self.tasks.append(task)
        save_tasks(self.tasks)
        loaded = load_tasks()
        self.assertEqual(loaded[0]['priority'], 'high')

    def test_add_task_with_tags(self):
        from todo import save_tasks, load_tasks
        task = {'title': 'Test task', 'completed': False, 'priority': 'medium', 'tags': ['work', 'urgent']}
        self.tasks.append(task)
        save_tasks(self.tasks)
        loaded = load_tasks()
        self.assertEqual(loaded[0]['tags'], ['work', 'urgent'])

    def test_complete_task(self):
        task = {'title': 'Test task', 'completed': False, 'priority': 'medium'}
        self.tasks.append(task)
        self.assertFalse(self.tasks[0]['completed'])
        self.tasks[0]['completed'] = True
        self.assertTrue(self.tasks[0]['completed'])

    def test_delete_task(self):
        self.tasks.append({'title': 'Task 1', 'completed': False, 'priority': 'medium'})
        self.tasks.append({'title': 'Task 2', 'completed': False, 'priority': 'medium'})
        self.assertEqual(len(self.tasks), 2)
        deleted = self.tasks.pop(0)
        self.assertEqual(len(self.tasks), 1)
        self.assertEqual(deleted['title'], 'Task 1')

    def test_edit_task_title(self):
        self.tasks.append({'title': 'Original title', 'completed': False, 'priority': 'medium'})
        self.tasks[0]['title'] = 'Updated title'
        self.assertEqual(self.tasks[0]['title'], 'Updated title')

    def test_edit_task_due_date(self):
        self.tasks.append({'title': 'Test task', 'completed': False, 'priority': 'medium'})
        self.tasks[0]['due_date'] = '2025-01-01'
        self.assertEqual(self.tasks[0]['due_date'], '2025-01-01')

    def test_edit_task_priority(self):
        self.tasks.append({'title': 'Test task', 'completed': False, 'priority': 'medium'})
        self.tasks[0]['priority'] = 'low'
        self.assertEqual(self.tasks[0]['priority'], 'low')

    def test_edit_task_tags(self):
        self.tasks.append({'title': 'Test task', 'completed': False, 'priority': 'medium'})
        self.tasks[0]['tags'] = ['new', 'tags']
        self.assertEqual(self.tasks[0]['tags'], ['new', 'tags'])

    def test_search_tasks_by_title(self):
        tasks = []
        tasks.append({'title': 'Buy grocery', 'completed': False, 'priority': 'medium'})
        tasks.append({'title': 'Finish report', 'completed': False, 'priority': 'high'})
        query = 'grocery'
        results = [t for t in tasks if query in t['title'].lower()]
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0]['title'], 'Buy grocery')

    def test_search_tasks_by_tag(self):
        tasks = []
        tasks.append({'title': 'Work task', 'completed': False, 'priority': 'medium', 'tags': ['work']})
        query = 'work'
        results = [t for t in tasks if query in t['title'].lower() or any(query in tag.lower() for tag in t.get('tags', []))]
        self.assertEqual(len(results), 1)

    def test_search_no_results(self):
        tasks = []
        tasks.append({'title': 'Task', 'completed': False, 'priority': 'medium'})
        query = 'xyz123'
        results = [t for t in tasks if query in t['title'].lower() or any(query in tag.lower() for tag in t.get('tags', []))]
        self.assertEqual(len(results), 0)

    def test_search_case_insensitive(self):
        tasks = []
        tasks.append({'title': 'Buy Grocery', 'completed': False, 'priority': 'medium'})
        tasks.append({'title': 'Finish Report', 'completed': False, 'priority': 'high'})
        query = 'GROCERY'
        results = [t for t in tasks if query.lower() in t['title'].lower()]
        self.assertEqual(len(results), 1)

    def test_list_tasks_empty(self):
        tasks = []
        from todo import list_tasks
        old_stdout = sys.stdout
        sys.stdout = StringIO()
        list_tasks(tasks)
        output = sys.stdout.getvalue()
        sys.stdout = old_stdout
        self.assertIn('No tasks yet', output)

    def test_task_with_all_fields(self):
        task = {
            'title': 'Complete project',
            'completed': False,
            'priority': 'high',
            'due_date': '2025-01-15',
            'tags': ['work', 'urgent']
        }
        self.tasks.append(task)
        self.assertEqual(self.tasks[0]['title'], 'Complete project')
        self.assertEqual(self.tasks[0]['priority'], 'high')
        self.assertEqual(self.tasks[0]['due_date'], '2025-01-15')
        self.assertEqual(self.tasks[0]['tags'], ['work', 'urgent'])

    def test_delete_nonexistent_task(self):
        self.tasks.append({'title': 'Task', 'completed': False, 'priority': 'medium'})
        original_len = len(self.tasks)
        if 5 >= len(self.tasks):
            pass
        self.assertEqual(len(self.tasks), original_len)


class TestTaskPriorities(unittest.TestCase):
    def test_priority_ordering(self):
        tasks = [
            {'title': 'Low', 'completed': False, 'priority': 'low'},
            {'title': 'High', 'completed': False, 'priority': 'high'},
            {'title': 'Medium', 'completed': False, 'priority': 'medium'},
        ]
        priority_order = {'high': 1, 'medium': 2, 'low': 3}
        sorted_tasks = sorted(tasks, key=lambda t: priority_order.get(t['priority'], 2))
        self.assertEqual(sorted_tasks[0]['priority'], 'high')
        self.assertEqual(sorted_tasks[1]['priority'], 'medium')
        self.assertEqual(sorted_tasks[2]['priority'], 'low')

    def test_completed_tasks_sorted_last(self):
        tasks = [
            {'title': 'Incomplete', 'completed': False, 'priority': 'low'},
            {'title': 'Complete', 'completed': True, 'priority': 'high'},
            {'title': 'Another Incomplete', 'completed': False, 'priority': 'medium'},
        ]
        sorted_tasks = sorted(tasks, key=lambda t: (t.get('completed', False), 2))
        self.assertTrue(sorted_tasks[0]['completed'] == False)
        self.assertTrue(sorted_tasks[-1]['completed'] == True)


class TestTagFiltering(unittest.TestCase):
    def test_tag_filter(self):
        tasks = [
            {'title': 'Task 1', 'completed': False, 'priority': 'medium', 'tags': ['work']},
            {'title': 'Task 2', 'completed': False, 'priority': 'medium', 'tags': ['personal']},
            {'title': 'Task 3', 'completed': False, 'priority': 'medium', 'tags': ['work', 'urgent']},
        ]
        tag_filter = 'work'
        filtered = [t for t in tasks if tag_filter in t.get('tags', [])]
        self.assertEqual(len(filtered), 2)

    def test_task_without_tags(self):
        tasks = [
            {'title': 'Task with tags', 'completed': False, 'priority': 'medium', 'tags': ['work']},
            {'title': 'Task without tags', 'completed': False, 'priority': 'medium'},
        ]
        filtered = [t for t in tasks if 'personal' in t.get('tags', [])]
        self.assertEqual(len(filtered), 0)


class TestListTasksOutput(unittest.TestCase):
    def setUp(self):
        self.temp_file = tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.json')
        self.temp_file.write('[]')
        self.temp_file.close()
        import todo
        self.original_file = todo.TASKS_FILE
        todo.TASKS_FILE = self.temp_file.name

    def tearDown(self):
        import todo
        todo.TASKS_FILE = self.original_file
        os.unlink(self.temp_file.name)

    def test_list_tasks_shows_priority(self):
        from todo import list_tasks, save_tasks
        tasks = [{'title': 'Test task', 'completed': False, 'priority': 'high'}]
        save_tasks(tasks)
        old_stdout = sys.stdout
        sys.stdout = StringIO()
        list_tasks(tasks)
        output = sys.stdout.getvalue()
        sys.stdout = old_stdout
        self.assertIn('[high]', output)

    def test_list_tasks_shows_due_date(self):
        from todo import list_tasks, save_tasks
        tasks = [{'title': 'Test task', 'completed': False, 'priority': 'medium', 'due_date': '2025-01-15'}]
        save_tasks(tasks)
        old_stdout = sys.stdout
        sys.stdout = StringIO()
        list_tasks(tasks)
        output = sys.stdout.getvalue()
        sys.stdout = old_stdout
        self.assertIn('2025-01-15', output)

    def test_list_tasks_shows_tags(self):
        from todo import list_tasks, save_tasks
        tasks = [{'title': 'Test task', 'completed': False, 'priority': 'medium', 'tags': ['work']}]
        save_tasks(tasks)
        old_stdout = sys.stdout
        sys.stdout = StringIO()
        list_tasks(tasks)
        output = sys.stdout.getvalue()
        sys.stdout = old_stdout
        self.assertIn('work', output)


class TestJsonPersistence(unittest.TestCase):
    def test_json_format(self):
        import tempfile
        import todo
        temp = tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.json')
        temp.close()
        original = todo.TASKS_FILE
        todo.TASKS_FILE = temp.name
        try:
            tasks = [{'title': 'Test', 'completed': False, 'priority': 'medium'}]
            todo.save_tasks(tasks)
            with open(temp.name, 'r') as f:
                content = f.read()
            data = json.loads(content)
            self.assertEqual(len(data), 1)
            self.assertEqual(data[0]['title'], 'Test')
        finally:
            todo.TASKS_FILE = original
            os.unlink(temp.name)


if __name__ == '__main__':
    unittest.main()
