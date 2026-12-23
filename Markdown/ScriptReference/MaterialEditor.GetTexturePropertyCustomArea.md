---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MaterialEditor.GetTexturePropertyCustomArea.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MaterialEditor.GetTexturePropertyCustomArea.html"
source_sha256: db3c85eacb37a10639ba0cef85e8bf42280f32ea6c145c87d3659de56f46ff5f
---

# [MaterialEditor](MaterialEditor.md).GetTexturePropertyCustomArea

## Declaration

```csharp
public Rect GetTexturePropertyCustomArea(Rect position);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | The total rect of the texture property. |

### Description

Returns the free rect below the label and before the large thumb object field. Is used for e.g. tiling and offset properties.
