---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VFX.VisualEffect.GetUInt.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VFX.VisualEffect.GetUInt.html"
source_sha256: d2f37d9842ab42556575072132e5a9bce4a2205d4c2bff480707d9dde9891c73
---

# [VisualEffect](VFX.VisualEffect.md).GetUInt

## Declaration

```csharp
public uint GetUInt(int nameID);
```

## Declaration

```csharp
public uint GetUInt(string name);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | The ID of the property. This is the same ID that [Shader.PropertyToID](Shader.PropertyToID.md) returns. |
| name | The name of the property. |

### Returns

**uint**
The value for the unsigned integer you specify. Returns `0` if [VisualEffect.HasUInt](VFX.VisualEffect.HasUInt.md) returns `false`.

### Description

Gets the value of a named unsigned integer property.
