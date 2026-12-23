---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MaterialPropertyBlock.GetMatrix.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MaterialPropertyBlock.GetMatrix.html"
source_sha256: 9a067361e23961af32342d1cd4d91372e0341beb54bf67669f552fd4607d399a
---

# [MaterialPropertyBlock](MaterialPropertyBlock.md).GetMatrix

## Declaration

```csharp
public Matrix4x4 GetMatrix(string name);
```

## Declaration

```csharp
public Matrix4x4 GetMatrix(int nameID);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | The name ID of the property retrieved by [Shader.PropertyToID](Shader.PropertyToID.md). |
| name | The name of the property. |

### Description

Get a matrix from the property block.

Returns identity matrix if not found.
