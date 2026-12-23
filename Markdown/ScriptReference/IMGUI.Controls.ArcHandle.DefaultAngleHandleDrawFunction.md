---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.ArcHandle.DefaultAngleHandleDrawFunction.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.ArcHandle.DefaultAngleHandleDrawFunction.html"
source_sha256: 97c7a8db0b159a40684d7d7b93f5df6bcd7a0d3b5894d32f08e9503cc9971403
---

# [ArcHandle](IMGUI.Controls.ArcHandle.md).DefaultAngleHandleDrawFunction

## Declaration

```csharp
public static void DefaultAngleHandleDrawFunction(int controlID,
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
| size | The size of the handle in the space of [Handles.matrix](Handles-matrix.md). Use HandleUtility.GetHandleSize if you want a constant screen-space size. |
| eventType | Event type for the handle to act upon. By design it handles [EventType.Layout](EventType.Layout.md) and [EventType.Repaint](EventType.Repaint.md) events. |

### Description

A [CapFunction](Handles.CapFunction.md) that draws a line terminated with [Handles.CylinderHandleCap](Handles.CylinderHandleCap.md).

This method is the default value assigned to [angleHandleDrawFunction](IMGUI.Controls.ArcHandle-angleHandleDrawFunction.md) for new [ArcHandle](IMGUI.Controls.ArcHandle.md) instances, and is not intended to be called on its own.
