---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Handles.CapFunction.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Handles.CapFunction.html"
source_sha256: 669a2c148a20794b2d5522de08428c942871c5519372135ea3f9035a61ec4377
---

# [Handles](Handles.md).CapFunction

## Declaration

```csharp
public delegate void CapFunction(int controlID,
Vector3 position,
Quaternion rotation,
float size,
EventType eventType);
```

### Parameters

| Parameter | Description |
| --- | --- |
| controlID | The control ID for the handle. |
| position | The position of the handle in the space of [Handles.matrix](Handles-matrix.md). |
| rotation | The rotation of the handle in the space of [Handles.matrix](Handles-matrix.md). |
| size | The size of the handle in world-space units. |
| eventType | Event type for the handle to act upon. By design it handles [EventType.Layout](EventType.Layout.md) and [EventType.Repaint](EventType.Repaint.md) events. |

### Description

The function to use for drawing the handle e.g. Handles.RectangleCap.

Custom CapFunction has two responsibilities:

1. For [EventType.Layout](EventType.Layout.md) event, call [HandleUtility.AddControl](HandleUtility.AddControl.md) to inform Unity about the distance of the handle from mouse position.
2. For [EventType.Repaint](EventType.Repaint.md) event, render the actual handle.
