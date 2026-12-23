---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VFX.VFXEventAttribute.SetMatrix4x4.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VFX.VFXEventAttribute.SetMatrix4x4.html"
source_sha256: 320da04fba67ae23e2f66617e5873329e53c2e170bdf4befc39ceb71403eb97c
---

# [VFXEventAttribute](VFX.VFXEventAttribute.md).SetMatrix4x4

## Declaration

```csharp
public void SetMatrix4x4(int nameID,
Matrix4x4 v);
```

## Declaration

```csharp
public void SetMatrix4x4(string name,
Matrix4x4 v);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | The ID of the property. This is the same ID that [Shader.PropertyToID](Shader.PropertyToID.md) returns. |
| name | The name of the property. |
| v | The new Matrix4x4 value. |

### Description

Use this method to set the value of a Matrix4x4 with the name you pass in.
