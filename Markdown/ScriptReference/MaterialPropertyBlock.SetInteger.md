---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MaterialPropertyBlock.SetInteger.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MaterialPropertyBlock.SetInteger.html"
source_sha256: 2bfbc70838a972d0de457a8e4c51e62f0467581cff4af584937106ec9f74a9c6
---

# [MaterialPropertyBlock](MaterialPropertyBlock.md).SetInteger

## Declaration

```csharp
public void SetInteger(int nameID,
int value);
```

## Declaration

```csharp
public void SetInteger(string name,
int value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| name | The name of the property. |
| nameID | The name ID of the property retrieved by [Shader.PropertyToID](Shader.PropertyToID.md). |
| value | The integer value to set. |

### Description

Adds a property to the block. If an integer property with the given name already exists, the old value is replaced.
