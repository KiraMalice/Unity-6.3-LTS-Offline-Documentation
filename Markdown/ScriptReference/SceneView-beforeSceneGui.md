---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneView-beforeSceneGui.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneView-beforeSceneGui.html"
source_sha256: ad8ab0d87d48bc902a36c861ca3ccde9f2ea92ae1076e4217b9ade2473283bd6
---

# [SceneView](SceneView.md).beforeSceneGui

## Declaration

```csharp

```

### Parameters

| Parameter | Description |
| --- | --- |
| value | The [[SceneView] that invokes this callback. |

### Description

The event issued when the OnGUI method is called.

Use this callback to queue meshes for rendering in the Scene view. To implement handles, tools, and UI, use [duringSceneGui](SceneView-duringSceneGui.md).
