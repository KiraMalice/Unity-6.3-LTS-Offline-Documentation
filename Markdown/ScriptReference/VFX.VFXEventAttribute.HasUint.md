---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VFX.VFXEventAttribute.HasUint.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VFX.VFXEventAttribute.HasUint.html"
source_sha256: 457ebf30a16e2b0aa5766c9769c04fc3ee6d09fdbd9048e608b11aa540876d3d
---

# [VFXEventAttribute](VFX.VFXEventAttribute.md).HasUint

## Declaration

```csharp
public bool HasUint(int nameID);
```

## Declaration

```csharp
public bool HasUint(string name);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | The ID of the property. This is the same ID that [Shader.PropertyToID](Shader.PropertyToID.md) returns. |
| name | The name of the property. |

### Description

Use this method to check if the VFXEventAttribute stores a unsigned integer with the name you pass in.
