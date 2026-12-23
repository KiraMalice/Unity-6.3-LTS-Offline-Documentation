---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VFX.VFXEventAttribute.HasVector2.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VFX.VFXEventAttribute.HasVector2.html"
source_sha256: 59c4e87191b164aff17a28fd2467eaa2b74d7a3491a060dac1f48299b0a8fe44
---

# [VFXEventAttribute](VFX.VFXEventAttribute.md).HasVector2

## Declaration

```csharp
public bool HasVector2(int nameID);
```

## Declaration

```csharp
public bool HasVector2(string name);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | The ID of the property. This is the same ID that [Shader.PropertyToID](Shader.PropertyToID.md) returns. |
| name | The name of the property. |

### Description

Use this method to check if the VFXEventAttribute stores a Vector2 with the name you pass in.
