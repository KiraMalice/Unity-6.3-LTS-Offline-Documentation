---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VFX.VisualEffect.HasVector3.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VFX.VisualEffect.HasVector3.html"
source_sha256: b378f9e41e25df9fbe5c0a02bfdb7edd390e76255ddbf4eba3b2a20cb44805ca
---

# [VisualEffect](VFX.VisualEffect.md).HasVector3

## Declaration

```csharp
public bool HasVector3(int nameID);
```

## Declaration

```csharp
public bool HasVector3(string name);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | The ID of the property. This is the same ID that [Shader.PropertyToID](Shader.PropertyToID.md) returns. |
| name | The name of the property. |

### Description

Checks if the Visual Effect can override a Vector3 with the name you pass in.
