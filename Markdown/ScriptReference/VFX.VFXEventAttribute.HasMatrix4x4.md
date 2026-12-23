---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VFX.VFXEventAttribute.HasMatrix4x4.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VFX.VFXEventAttribute.HasMatrix4x4.html"
source_sha256: 3c2a5a5773180d9d8a2d9db4e3ebefca5a92c1f4ac0ac48916a345e38686e7fb
---

# [VFXEventAttribute](VFX.VFXEventAttribute.md).HasMatrix4x4

## Declaration

```csharp
public bool HasMatrix4x4(int nameID);
```

## Declaration

```csharp
public bool HasMatrix4x4(string name);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | The ID of the property. This is the same ID that [Shader.PropertyToID](Shader.PropertyToID.md) returns. |
| name | The name of the property. |

### Description

Use this method to check if the VFXEventAttribute stores a Matrix4x4 with the name you pass in.
