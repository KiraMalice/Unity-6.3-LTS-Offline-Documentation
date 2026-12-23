---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EventType.MouseEnterWindow.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EventType.MouseEnterWindow.html"
source_sha256: 505f40322c6dbdb135796eb52f0dc4213684c0249de232a3ba5792eb3c09db08
---

# [EventType](EventType.md).MouseEnterWindow

## Declaration

```csharp

```

### Description

Mouse entered a window (Editor views only).

The user hovered the mouse over a window without any buttons being held down. This event is sent once, as the mouse enters the window.  
  
Note that this event is only sent in the Editor for [EditorWindow](EditorWindow.md) windows which have [EditorWindow.wantsMouseEnterLeaveWindow](EditorWindow-wantsMouseEnterLeaveWindow.md)
set to true. Mouse enter or leave window events are never sent in the games.
