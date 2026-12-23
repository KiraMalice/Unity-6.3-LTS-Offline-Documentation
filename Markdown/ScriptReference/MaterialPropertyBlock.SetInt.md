---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MaterialPropertyBlock.SetInt.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MaterialPropertyBlock.SetInt.html"
source_sha256: c3b207b1804f3922710fb15aea5b5068c7b9b11e0a2bc33a6f60c87baa8ce7f6
---

# [MaterialPropertyBlock](MaterialPropertyBlock.md).SetInt

## Declaration

```csharp
public void SetInt(int nameID,
int value);
```

## Declaration

```csharp
public void SetInt(string name,
int value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| name | The name of the property. |
| nameID | The name ID of the property retrieved by [Shader.PropertyToID](Shader.PropertyToID.md). |
| value | The int value to set. |

### Description

This method is deprecated. Use [SetFloat](MaterialPropertyBlock.SetFloat.md) or [SetInteger](MaterialPropertyBlock.SetInteger.md) instead.

Additional resources: [SetFloat](MaterialPropertyBlock.SetFloat.md).
