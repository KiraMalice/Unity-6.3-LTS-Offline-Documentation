---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VFX.VFXEventAttribute.HasFloat.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VFX.VFXEventAttribute.HasFloat.html"
source_sha256: a67e1d0f9b7481c3cb4bb61210f5c684aa39f1039e766b429c58e249a76aa964
---

# [VFXEventAttribute](VFX.VFXEventAttribute.md).HasFloat

## Declaration

```csharp
public bool HasFloat(int nameID);
```

## Declaration

```csharp
public bool HasFloat(string name);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | The ID of the property. This is the same ID that [Shader.PropertyToID](Shader.PropertyToID.md) returns. |
| name | The name of the property. |

### Description

Use this method to check if the VFXEventAttribute stores a float with the name you pass in.
