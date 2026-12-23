---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Shader.SetGlobalMatrixArray.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Shader.SetGlobalMatrixArray.html"
source_sha256: 6c6d0430704ae41df907cc49b4a052ede4bb1745534d635cf3708153eebfa243
---

# [Shader](Shader.md).SetGlobalMatrixArray

[Switch to Manual](../Manual/class-Shader.md "Go to Shader Component in the Manual")

## Declaration

```csharp
public static void SetGlobalMatrixArray(string name,
Matrix4x4[] values);
```

## Declaration

```csharp
public static void SetGlobalMatrixArray(int nameID,
Matrix4x4[] values);
```

## Declaration

```csharp
public static void SetGlobalMatrixArray(string name,
List<Matrix4x4> values);
```

## Declaration

```csharp
public static void SetGlobalMatrixArray(int nameID,
List<Matrix4x4> values);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | The name ID of the property retrieved by [Shader.PropertyToID](Shader.PropertyToID.md). |
| name | The name of the property. |

### Description

Sets a global matrix array property for all shaders.

Global properties are used if a shader needs them but the material does
not have them defined (for example, if the shader does not expose them
in `Properties` block).  
  
Additional resources: [SetGlobalMatrix](Shader.SetGlobalMatrix.md).
