---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.GraphView.StickyNoteChangeEvent.GetPooled.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.GraphView.StickyNoteChangeEvent.GetPooled.html"
source_sha256: 6c9ed92bfd9a84d94c10d921569ccd861d0f9fb33a5f174adf4b903f980a6df6
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [StickyNoteChangeEvent](Experimental.GraphView.StickyNoteChangeEvent.md).GetPooled(StickyNote,Change)

## Declaration

```csharp

```

### Parameters

| Parameter | Description |
| --- | --- |
| target | The target [StickyNote]. |
| change | The type of change. |

### Returns

**void**
Returns an initialized event.

### Description

Gets an event from the event pool and initializes it with the given values. Use this function instead of creating new events. Events obtained using this method need to be released back to the pool. You can use `Dispose()` to release them.
