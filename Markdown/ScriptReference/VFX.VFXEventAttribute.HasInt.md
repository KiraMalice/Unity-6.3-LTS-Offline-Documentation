---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VFX.VFXEventAttribute.HasInt.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VFX.VFXEventAttribute.HasInt.html"
source_sha256: 580f5882215c2e8efbb0c8aa6879587231d4924e3d2d29683454519600e1bade
---

# [VFXEventAttribute](VFX.VFXEventAttribute.md).HasInt

## Declaration

```csharp
public bool HasInt(int nameID);
```

## Declaration

```csharp
public bool HasInt(string name);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | The ID of the property. This is the same ID that [Shader.PropertyToID](Shader.PropertyToID.md) returns. |
| name | The name of the property. |

### Description

Use this method to check if the VFXEventAttribute stores a integer with the name you pass in.
