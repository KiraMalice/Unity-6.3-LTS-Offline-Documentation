---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneView-duringSceneGui.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneView-duringSceneGui.html"
source_sha256: 81dedad14039f6845943357a6339ca19e5228fe340fcf66f1189451c05d050ef
---

# [SceneView](SceneView.md).duringSceneGui

## Declaration

```csharp

```

### Parameters

| Parameter | Description |
| --- | --- |
| value | The Scene view invoking this callback. |

### Description

Subscribe to this event to receive a callback whenever the Scene view calls the OnGUI method.

Use this event to implement custom handles and user interface.
If you want to draw elements in the Scene view, for instance by using `Graphics.DrawMeshNow`, only do so during [EventType.Repaint](EventType.Repaint.md).
