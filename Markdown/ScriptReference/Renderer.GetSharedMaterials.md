---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Renderer.GetSharedMaterials.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Renderer.GetSharedMaterials.html"
source_sha256: 25f159577956ed12c535d4cd9fc03bedb66b514b3a8cf80e668e49918e2168ae
---

# [Renderer](Renderer.md).GetSharedMaterials

## Declaration

```csharp
public void GetSharedMaterials(List<Material> m);
```

### Parameters

| Parameter | Description |
| --- | --- |
| m | A list of materials to populate. |

### Description

Returns all the shared materials of this object.

Use this method instead of [sharedMaterials](Renderer-sharedMaterials.md) if you control the life cycle of the list passed in and you want to avoid allocating a new array with every access.
