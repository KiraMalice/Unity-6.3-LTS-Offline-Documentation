---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VFX.VFXEventAttribute.SetBool.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VFX.VFXEventAttribute.SetBool.html"
source_sha256: befaeae117fcbaebe45978fd3fd0ca6936da9e365bbf55940de5637e52118d6d
---

# [VFXEventAttribute](VFX.VFXEventAttribute.md).SetBool

## Declaration

```csharp
public void SetBool(int nameID,
bool b);
```

## Declaration

```csharp
public void SetBool(string name,
bool b);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | The ID of the property. This is the same ID that [Shader.PropertyToID](Shader.PropertyToID.md) returns. |
| name | The name of the property. |
| b | The new bool value. |

### Description

Use this method to set the value of a bool with the name you pass in.
