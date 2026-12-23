---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VFX.VisualEffect.SetUInt.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VFX.VisualEffect.SetUInt.html"
source_sha256: 1d85f6cc076ad5ae63fb518130f73228a7a8d8ba15c164e7829730095e601dc3
---

# [VisualEffect](VFX.VisualEffect.md).SetUInt

## Declaration

```csharp
public void SetUInt(int nameID,
uint i);
```

## Declaration

```csharp
public void SetUInt(string name,
uint i);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | The ID of the property. This is the same ID that [Shader.PropertyToID](Shader.PropertyToID.md) returns. |
| name | The name of the property. |
| i | The new unsigned integer value. |

### Description

Sets the value of a named unsigned integer property.

Automatically changes overridden state for this property to true.
