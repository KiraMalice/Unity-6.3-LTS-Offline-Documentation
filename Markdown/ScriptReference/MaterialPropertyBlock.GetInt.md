---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MaterialPropertyBlock.GetInt.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MaterialPropertyBlock.GetInt.html"
source_sha256: c2d60d23c34ddec5f6f1073a2305ff794a995dd9730c6601da382687c2a699a3
---

# [MaterialPropertyBlock](MaterialPropertyBlock.md).GetInt

## Declaration

```csharp
public int GetInt(string name);
```

## Declaration

```csharp
public int GetInt(int nameID);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | The name ID of the property retrieved by [Shader.PropertyToID](Shader.PropertyToID.md). |
| name | The name of the property. |

### Description

This method is deprecated. Use [GetFloat](MaterialPropertyBlock.GetFloat.md) or [GetInteger](MaterialPropertyBlock.GetInteger.md) instead.

Returns zero if not found.
