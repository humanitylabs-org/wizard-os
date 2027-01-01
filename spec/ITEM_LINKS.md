# Item links: an agent's link opens that exact item

**Status: in use** ([wizard-os#2017](https://github.com/humanitylabs-org/wizard-os/issues/2017), Miguel, 1 Jan 2027).

When an agent files a report, writes a draft or adds an event, the owner should get one tap to that exact item, not to
the app's front page. So every app that keeps items gives each one a link, and every agent tool that makes or returns an
item returns it.

## The link

```
/wizard-os-home/?open=<app id>&page=<place in the app>
```

- `<app id>` is the `id` in the app's `wizard.md`. The shell knows where that app lives; the app doesn't have to.
- `<place in the app>` is an address relative to the app's own, percent-encoded as one value. Use a fragment:
  `#<kind>=<item id>`, for example `#item=local-123`, `#task=<uuid>`, `#note=Ideas%2FBoat.md`. An app that already has an
  address for one item (`#/m/<id>`, `files/<path>`) uses that.
- Encode the id for the fragment first, then encode the whole place for `page=`. So the note `My plan.md` becomes
  `&page=%23note%3DMy%2520plan.md`. The shell refuses a place with a space, a scheme, a leading slash or a `..` step.
- It is relative: no host name, no token, nothing about the owner. It works in a chat on the phone and on the desktop, in
  an app's own window and with the browser boundary on.

A fragment matters: the shell hands it to an app that is already open as a `hashchange`, without reloading it. A
different path or `?query` reloads the app, which stops what is playing and can lose what he was typing.

## In the tools

- The answer carries the link in a field named **`link`** on the item itself: in lists, in single reads, and in the
  answer to a create or a change. Something the owner can't open (deleted, archived) has no `link`.
- When an item already has a `link` that means something else (the source of a suggested
  task, the web page of a
  calendar event or a podcast), the field is **`item_link`**.
- The tool's description and the app's skill say what it opens, and that the agent gives it to the owner as a Markdown
  link, copied exactly.
- The link only opens the item. It never sends, approves, deletes or changes anything.

## In the app's page

1. Read the fragment after the first load is done, and again on `hashchange`. The shell may deliver it while the page is
   still loading: an item that is not loaded yet is not "gone", and neither is one that a saved or stale answer misses.
   When two links come quickly, the last one wins.
2. Take the fragment off the address with `history.replaceState`, so a reload or Back never opens the item again. (An app
   whose own pages live in the fragment keeps it.)
3. Open exactly that item, also when a filter, a search or a folded group hides it.
4. Keep what the owner is typing. If it can't be kept, ask him to save or close it first and open nothing.
5. When the item is not there any more, say so in one plain line and show the app as usual.

Back leads from the item to the app's own list, as if he had tapped it there.

## Which apps

| App | Items | Place |
|---|---|---|
| Feedback | a report or request | `#item=<id>` |
| Mail | a draft, a message, a folder | `#draft=…`, `#msg=…`, `#folder=…` (behind Mail's switch `agent-links`, [wizard-mail#93](https://github.com/humanitylabs-org/wizard-mail/issues/93)) |
| Calendar | an event (`item_link`) | `#event=<id>&day=<date>` |
| Notes | a note | `#note=<path>` |
| Tasks | a task, a suggestion (`item_link`) | `#task=<id>`, `#suggestion=<id>` |
| Contacts | a person | `#contact=<id>` |
| Messages | a chat, with its waiting draft | `#chat=<id>` |
| Recorder | a recording | `#/m/<id>` |
| Files | a file or folder | `files/<path>` |
| Movies | a title | `#movie=<id>` |
| Music | a playlist | `#playlist=<id>` |
| Podcasts | an episode, a show (`item_link`) | `#episode=<id>`, `#show=<id>` |
| Wisdom | a chapter | `#/read/<id>` |
| Social | a post | `?post=<url>` |
| Finances | a transaction | `#tx=<source>:<id>` |
| Second Hand | an item | `#/item/<id>` |
| Morning Report | an edition | `#date=<day>` |

Photos returns `open`, a link to the photo in the gallery. Apps without items of their own (Search, Translator, the
connectors) have nothing to link.
