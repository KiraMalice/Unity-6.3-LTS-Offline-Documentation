---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VFX.VisualEffect.HasInt.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VFX.VisualEffect.HasInt.html"
source_sha256: 92133559487bb49f98db3470e07b05d2e1e6bd788f5fbfa7cef11dff70201b01
---

# [VisualEffect](VFX.VisualEffect.md).HasInt

## Declaration

```csharp
public bool HasInt(int nameID);
```

## Declaration

```csharp
public bool HasInt(string name);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | The ID of the property. This is the same ID that [Shader.PropertyToID](Shader.PropertyToID.md) returns. |
| name | The name of the property. |

### Description

Checks if the Visual Effect can override an integer with the name you pass in.
