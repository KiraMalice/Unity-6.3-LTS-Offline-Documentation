---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorWindow-wantsLessLayoutEvents.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorWindow-wantsLessLayoutEvents.html"
source_sha256: 064e2e5957737752dabbfd49e69912a53bfcdde694aa10da9fb395ca0f2dfff2
---

# [EditorWindow](EditorWindow.md).wantsLessLayoutEvents

## Declaration

```csharp
public bool wantsLessLayoutEvents;
```

### Description

Specifies whether a layout pass is performed before all user events (for example, [EventType.MouseDown](EventType.MouseDown.md) or [EventType.KeyDown](EventType.KeyDown.md)), or is only performed before repaint events.

When set to true, a layout pass is only performed before repaint events. When set to false, a layout pass is performed before any user event.
