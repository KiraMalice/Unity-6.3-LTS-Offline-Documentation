---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EventType.MouseMove.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EventType.MouseMove.html"
source_sha256: 6d55b603ce01c4e16b90a670f94f6af6907b550e11c9c5d4257521163ccb6639
---

# [EventType](EventType.md).MouseMove

## Declaration

```csharp

```

### Description

Mouse was moved (Editor views only).

The mouse was moved without any buttons being held down. Use [Event.mousePosition](Event-mousePosition.md) and [Event.delta](Event-delta.md) to determine mouse motion.  
  
Note that this event is only sent in the Editor for [EditorWindow](EditorWindow.md) windows which have [EditorWindow.wantsMouseMove](EditorWindow-wantsMouseMove.md)
set to true. Mouse move events are never sent in the games.
