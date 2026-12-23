---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EventType.MouseLeaveWindow.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EventType.MouseLeaveWindow.html"
source_sha256: 3efb4733c7776714b80d70451a0a664e323943bf19b4067597aabe5953ac5a6c
---

# [EventType](EventType.md).MouseLeaveWindow

## Declaration

```csharp

```

### Description

Mouse left a window (Editor views only).

The user moved the mouse out of a window without any buttons being held down. This event is sent once, as the mouse leaves the window.  
  
Note that this event is only sent in the Editor for [EditorWindow](EditorWindow.md) windows which have [EditorWindow.wantsMouseEnterLeaveWindow](EditorWindow-wantsMouseEnterLeaveWindow.md)
set to true. Mouse enter or leave window events are never sent in the games.
