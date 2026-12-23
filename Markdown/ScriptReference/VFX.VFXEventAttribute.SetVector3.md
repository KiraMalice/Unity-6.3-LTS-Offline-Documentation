---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VFX.VFXEventAttribute.SetVector3.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VFX.VFXEventAttribute.SetVector3.html"
source_sha256: ae2bf2b3d70ce3cc572852e9892610c20755d2e058fed1c3e99565d997d0e122
---

# [VFXEventAttribute](VFX.VFXEventAttribute.md).SetVector3

## Declaration

```csharp
public void SetVector3(int nameID,
Vector3 v);
```

## Declaration

```csharp
public void SetVector3(string name,
Vector3 v);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | The ID of the property. This is the same ID that [Shader.PropertyToID](Shader.PropertyToID.md) returns. |
| name | The name of the property. |
| v | The new Vector3 value. |

### Description

Use this method to set the value of a Vector3 with the name you pass in.
