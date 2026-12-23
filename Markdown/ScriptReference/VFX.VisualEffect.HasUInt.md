---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VFX.VisualEffect.HasUInt.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VFX.VisualEffect.HasUInt.html"
source_sha256: 9fb4fb05d4c4e163b19511ac8e69b1c37c97e36eb50009ccdeda3052ee17ed2d
---

# [VisualEffect](VFX.VisualEffect.md).HasUInt

## Declaration

```csharp
public bool HasUInt(int nameID);
```

## Declaration

```csharp
public bool HasUInt(string name);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | The ID of the property. This is the same ID that [Shader.PropertyToID](Shader.PropertyToID.md) returns. |
| name | The name of the property. |

### Description

Checks if the Visual Effect can override an unsigned integer with the name you pass in.
