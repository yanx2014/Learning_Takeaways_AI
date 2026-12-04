from dataclasses import replace

from learning_takeaways.hooks.chat_cleanup import ChatCandidate, assess


def test_legacy_chat_cleanup_fails_closed():
    good = ChatCandidate('worker', 'Asynchronous job 1-3', 'project', 'idle', ())
    def check(candidate):
        return assess(candidate, project_id='project', main_chat_id='main')
    assert check(good).allowed
    assert check(good).match_location == 'title'
    for candidate in (replace(good, chat_id='main'), replace(good, project_id=None),
                      replace(good, project_id='other'), replace(good, status='notLoaded'),
                      replace(good, status='running'), replace(good, children=None),
                      replace(good, children=('child',)), replace(good, title='Asynchronous job')):
        assert not check(candidate).allowed
    from_message = replace(good, title='other', match_in_accessible_messages=True)
    assert check(from_message).match_location == 'message'
    assert not assess(good, project_id='', main_chat_id='main').allowed
