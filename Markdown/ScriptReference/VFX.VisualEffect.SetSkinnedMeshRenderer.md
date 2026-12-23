---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VFX.VisualEffect.SetSkinnedMeshRenderer.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VFX.VisualEffect.SetSkinnedMeshRenderer.html"
source_sha256: 613b43534f9b4af4027bb31b4fdbdeae202cd53818a06b1740e2e1f011e53b2f
---

# [VisualEffect](VFX.VisualEffect.md).SetSkinnedMeshRenderer

## Declaration

```csharp
public void SetSkinnedMeshRenderer(string name,
SkinnedMeshRenderer m);
```

## Declaration

```csharp
public void SetSkinnedMeshRenderer(int nameID,
SkinnedMeshRenderer m);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | The ID of the property. This is the same ID that [Shader.PropertyToID](Shader.PropertyToID.md) returns. |
| name | The name of the property. |
| m | The new Skinned Mesh Renderer value. |

### Description

Sets the value of a named Skinned Mesh Renderer property.

Automatically changes overridden state for this property to true.
