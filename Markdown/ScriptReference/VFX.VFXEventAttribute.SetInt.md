---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VFX.VFXEventAttribute.SetInt.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VFX.VFXEventAttribute.SetInt.html"
source_sha256: 760a97d64694a615fa18da1d4e67895ed25ec5b1dfeba90555b44f665bbbe973
---

# [VFXEventAttribute](VFX.VFXEventAttribute.md).SetInt

## Declaration

```csharp
public void SetInt(int nameID,
int i);
```

## Declaration

```csharp
public void SetInt(string name,
int i);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | The ID of the property. This is the same ID that [Shader.PropertyToID](Shader.PropertyToID.md) returns. |
| name | The name of the property. |
| i | The new integer value. |

### Description

Use this method to set the value of an integer with the name you pass in.
