---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VFX.VFXEventAttribute.HasBool.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VFX.VFXEventAttribute.HasBool.html"
source_sha256: d8c22a0dbdde3f089ce9fb91e61a66e28e0abb19f0cb9869f16155c64cf9aa00
---

# [VFXEventAttribute](VFX.VFXEventAttribute.md).HasBool

## Declaration

```csharp
public bool HasBool(int nameID);
```

## Declaration

```csharp
public bool HasBool(string name);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | The ID of the property. This is the same ID that [Shader.PropertyToID](Shader.PropertyToID.md) returns. |
| name | The name of the property. |

### Description

Use this method to check if the VFXEventAttribute stores a bool with the name you pass in.
