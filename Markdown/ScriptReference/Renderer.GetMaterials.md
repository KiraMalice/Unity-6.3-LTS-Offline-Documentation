---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Renderer.GetMaterials.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Renderer.GetMaterials.html"
source_sha256: f40bd1bf8d6bb7093e841741b1b8d7495fb6407bfb8d083b63aad34d7feb98ba
---

# [Renderer](Renderer.md).GetMaterials

## Declaration

```csharp
public void GetMaterials(List<Material> m);
```

### Parameters

| Parameter | Description |
| --- | --- |
| m | A list of materials to populate. |

### Description

Returns all the instantiated materials of this object.

Use this method instead of [materials](Renderer-materials.md) if you control the life cycle of the list passed in and you want to avoid allocating a new array with every access.
