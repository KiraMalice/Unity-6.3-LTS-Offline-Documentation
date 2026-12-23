---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ObjectChangeEvents.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ObjectChangeEvents.html"
source_sha256: 830674afdca212fcfa9dae9ae3d88e210a6df0225a72695d6f097dbe26451cbb
---

# ObjectChangeEvents

class in
UnityEditor

## Declaration

```csharp

```

### Description

Exposes events that allow you to track undoable changes to objects in the editor.

Any undoable change to any object loaded in the editor (both [GameObject](GameObject.md) and assets such as [Material](Material.md) object) are recorded and exposed as a stream of events. See [ObjectChangeKind](ObjectChangeKind.md) for more information as to which types of changes are recorded.
Undoing and redoing changes also records events. The stream of events is flushed once per frame. User interactions in the editor may map to multiple events in the event stream.

### Events

| Event | Description |
| --- | --- |
| [changesPublished](ObjectChangeEvents-changesPublished.md) | Event that is raised once per frame if any undoable changes have been recorded. |

### Delegates

| Delegate | Description |
| --- | --- |
| [ObjectChangeEventsHandler](ObjectChangeEvents.ObjectChangeEventsHandler.md) | The delegate used for the event publishing the object changes. |
