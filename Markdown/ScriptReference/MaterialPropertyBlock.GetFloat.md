---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MaterialPropertyBlock.GetFloat.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MaterialPropertyBlock.GetFloat.html"
source_sha256: c941a8328a51c3f92e2872a4b325634b7d9fa887cc5bdd1665eec2370e499e35
---

# [MaterialPropertyBlock](MaterialPropertyBlock.md).GetFloat

## Declaration

```csharp
public float GetFloat(string name);
```

## Declaration

```csharp
public float GetFloat(int nameID);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | The name ID of the property retrieved by [Shader.PropertyToID](Shader.PropertyToID.md). |
| name | The name of the property. |

### Description

Get a float from the property block.

Returns zero if not found.
