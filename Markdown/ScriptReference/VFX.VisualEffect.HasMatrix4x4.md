---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VFX.VisualEffect.HasMatrix4x4.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VFX.VisualEffect.HasMatrix4x4.html"
source_sha256: 509eddd3959980e9c3b351bba5db9fa6b692953982b9b10eb76763338aae79d5
---

# [VisualEffect](VFX.VisualEffect.md).HasMatrix4x4

## Declaration

```csharp
public bool HasMatrix4x4(int nameID);
```

## Declaration

```csharp
public bool HasMatrix4x4(string name);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | The ID of the property. This is the same ID that [Shader.PropertyToID](Shader.PropertyToID.md) returns. |
| name | The name of the property. |

### Description

Checks if the Visual Effect can override a Matrix4x4 with the name you pass in.
