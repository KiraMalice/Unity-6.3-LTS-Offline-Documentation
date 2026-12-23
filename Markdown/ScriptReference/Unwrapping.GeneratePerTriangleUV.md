---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unwrapping.GeneratePerTriangleUV.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unwrapping.GeneratePerTriangleUV.html"
source_sha256: 844e172fd1ab1428206b8dc1eb7f50d3288ec9b0b49d011e0e6d814954c0b24e
---

# [Unwrapping](Unwrapping.md).GeneratePerTriangleUV

## Declaration

```csharp
public static Vector2[] GeneratePerTriangleUV(Mesh src);
```

### Parameters

| Parameter | Description |
| --- | --- |
| src | The source mesh to generate UVs for. |

### Returns

**Vector2[]**
The list of UVs generated.

### Description

Will generate per-triangle uv (3 UVs for each triangle) with default settings.

You'll need to merge them yourself.

---

## Declaration

```csharp
public static Vector2[] GeneratePerTriangleUV(Mesh src,
UnwrapParam settings);
```

### Parameters

| Parameter | Description |
| --- | --- |
| src | The source mesh to generate UVs for. |
| settings | Allows you to specify custom parameters to control the unwrapping. |

### Returns

**Vector2[]**
The list of UVs generated.

### Description

Will generate per-triangle uv (3 UVs for each triangle) with provided settings.

You'll need to merge them yourself.
