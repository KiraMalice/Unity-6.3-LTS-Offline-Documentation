---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VFX.VFXEventAttribute.SetUint.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VFX.VFXEventAttribute.SetUint.html"
source_sha256: 6fac4bdf928a813fff03a894eef7d9a29bb2b8832f7b7a828f30c0809cbe4a4a
---

# [VFXEventAttribute](VFX.VFXEventAttribute.md).SetUint

## Declaration

```csharp
public void SetUint(int nameID,
uint i);
```

## Declaration

```csharp
public void SetUint(string name,
uint i);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | The ID of the property. This is the same ID that [Shader.PropertyToID](Shader.PropertyToID.md) returns. |
| name | The name of the property. |
| i | The new unsigned integer value. |

### Description

Use this method to set the value of an unsigned integer with the name you pass in.
