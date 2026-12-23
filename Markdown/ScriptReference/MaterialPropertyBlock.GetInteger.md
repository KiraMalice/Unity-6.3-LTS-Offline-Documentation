---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MaterialPropertyBlock.GetInteger.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MaterialPropertyBlock.GetInteger.html"
source_sha256: aa2190e551b2eebc4d87cc7cdb5aa64f6977f76fc3d1a207627a32d97a169aa9
---

# [MaterialPropertyBlock](MaterialPropertyBlock.md).GetInteger

## Declaration

```csharp
public int GetInteger(string name);
```

## Declaration

```csharp
public int GetInteger(int nameID);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | The name ID of the property retrieved by [Shader.PropertyToID](Shader.PropertyToID.md). |
| name | The name of the property. |

### Description

Get an integer from the property block.

Returns zero if not found.
