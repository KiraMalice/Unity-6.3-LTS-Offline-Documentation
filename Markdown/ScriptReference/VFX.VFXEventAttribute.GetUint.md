---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VFX.VFXEventAttribute.GetUint.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VFX.VFXEventAttribute.GetUint.html"
source_sha256: cda24325d09fb036b5f27c911a225793ec02958d505b71d84bf2a3d4bfea718d
---

# [VFXEventAttribute](VFX.VFXEventAttribute.md).GetUint

## Declaration

```csharp
public uint GetUint(int nameID);
```

## Declaration

```csharp
public uint GetUint(string name);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | The ID of the property. This is the same ID that [Shader.PropertyToID](Shader.PropertyToID.md) returns. |
| name | The name of the property. |

### Returns

**uint**
The value for the int you specify. Returns `0` if [VFXEventAttribute.HasUint](VFX.VFXEventAttribute.HasUint.md) returns `false`.

### Description

Use this method to get the value of a named unsigned integer property from the VFXEventAttribute.
