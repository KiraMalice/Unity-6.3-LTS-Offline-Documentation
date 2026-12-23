---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VFX.VisualEffect.GetSkinnedMeshRenderer.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VFX.VisualEffect.GetSkinnedMeshRenderer.html"
source_sha256: 9ccada6251829d26f6ab9bbd1075338af1c3bec03df2430c6e0e85c1db04bfc3
---

# [VisualEffect](VFX.VisualEffect.md).GetSkinnedMeshRenderer

## Declaration

```csharp
public SkinnedMeshRenderer GetSkinnedMeshRenderer(string name);
```

## Declaration

```csharp
public SkinnedMeshRenderer GetSkinnedMeshRenderer(int nameID);
```

### Parameters

| Parameter | Description |
| --- | --- |
| name | The ID of the property. This is the same ID that [Shader.PropertyToID](Shader.PropertyToID.md) returns. |
| nameID | The name of the property. |

### Returns

**SkinnedMeshRenderer**
The value for the Skinned Mesh Renderer you specify. Returns `null` if [VisualEffect.HasSkinnedMeshRenderer](VFX.VisualEffect.HasSkinnedMeshRenderer.md) returns `false`.

### Description

Gets the value of a named Skinned Mesh Renderer property.
