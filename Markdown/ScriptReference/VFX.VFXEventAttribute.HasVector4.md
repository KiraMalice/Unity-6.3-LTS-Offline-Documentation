---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VFX.VFXEventAttribute.HasVector4.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VFX.VFXEventAttribute.HasVector4.html"
source_sha256: 37565fa1c694128984a648a0d212a03979ce747d3ea4676788ef69c1ab225065
---

# [VFXEventAttribute](VFX.VFXEventAttribute.md).HasVector4

## Declaration

```csharp
public bool HasVector4(int nameID);
```

## Declaration

```csharp
public bool HasVector4(string name);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | The ID of the property. This is the same ID that [Shader.PropertyToID](Shader.PropertyToID.md) returns. |
| name | The name of the property. |

### Description

Use this method to check if the VFXEventAttribute stores a Vector4 with the name you pass in.
