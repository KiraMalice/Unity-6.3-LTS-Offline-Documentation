---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneView.AlignViewToObject.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneView.AlignViewToObject.html"
source_sha256: 01c05eaf3f234f05fbba542a169a3f3b7cd9b6e55395b1b33d445683cbf39ac6
---

# [SceneView](SceneView.md).AlignViewToObject

## Declaration

```csharp
public void AlignViewToObject(Transform t);
```

### Parameters

| Parameter | Description |
| --- | --- |
| t | The transform to frame in the Scene view. |

### Description

Moves the Scene view to frame a transform.

This sets the scene pivot, rotation, and [size](SceneView-size.md) to look at a transform.
