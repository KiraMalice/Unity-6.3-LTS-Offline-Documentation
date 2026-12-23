---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VFX.VFXEventAttribute.HasVector3.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VFX.VFXEventAttribute.HasVector3.html"
source_sha256: d201f5b55b296f8ba5263be6810dffce7e1ae403e5dc3c8e66a2675b14496124
---

# [VFXEventAttribute](VFX.VFXEventAttribute.md).HasVector3

## Declaration

```csharp
public bool HasVector3(int nameID);
```

## Declaration

```csharp
public bool HasVector3(string name);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | The ID of the property. This is the same ID that [Shader.PropertyToID](Shader.PropertyToID.md) returns. |
| name | The name of the property. |

### Description

Use this method to check if the VFXEventAttribute stores a Vector3 with the name you pass in.
