---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Handles.DrawSelectionFrame.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Handles.DrawSelectionFrame.html"
source_sha256: d6eff02a52434dbd788bb5016865917c5e4463c3ab41c385c69f0f635e07b4cb
---

# [Handles](Handles.md).DrawSelectionFrame

## Declaration

```csharp
public static void DrawSelectionFrame(int controlID,
Vector3 position,
Quaternion rotation,
float size,
EventType eventType);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | The position of the handle in the space of [Handles.matrix](Handles-matrix.md). |
| rotation | The rotation of the handle in the space of [Handles.matrix](Handles-matrix.md). |
| size | The size of the handle in the space of [Handles.matrix](Handles-matrix.md). Use [HandleUtility.GetHandleSize](HandleUtility.GetHandleSize.md) if you want a constant screen space size. |
| controlID | The control ID for the handle. |
| eventType | The type of event for the handle to act on. You can only use this function with [EventType.Repaint](EventType.Repaint.md). |

### Description

Creates a square at a position and rotation with a specified size.
