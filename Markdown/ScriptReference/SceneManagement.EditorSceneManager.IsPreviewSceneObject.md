---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneManagement.EditorSceneManager.IsPreviewSceneObject.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneManagement.EditorSceneManager.IsPreviewSceneObject.html"
source_sha256: 92e066e07f1d48913e3ec6ba4c1296be65f32fc3416cb95a73b79cdf382d364c
---

# [EditorSceneManager](SceneManagement.EditorSceneManager.md).IsPreviewSceneObject

## Declaration

```csharp
public static bool IsPreviewSceneObject(Object obj);
```

### Parameters

| Parameter | Description |
| --- | --- |
| obj | The object to check. |

### Returns

**bool**
Returns true if this object is part of a preview scene.

### Description

Checks whether an object is part of a preview scene.

A preview scene is an Editor-only scene that isn't displayed in the Hierarchy window. You can use preview scenes for tooling that needs to access GameObjects but where the scene shouldn't be displayed in the Hierarchy. Examples of preview scenes are the preview area in the bottom of the Inspector, and the scene used when editing a prefab in Prefab Mode.
