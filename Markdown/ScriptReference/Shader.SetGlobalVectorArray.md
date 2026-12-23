---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Shader.SetGlobalVectorArray.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Shader.SetGlobalVectorArray.html"
source_sha256: 59f97dbc4d119ba1664dd17c5ae086301c64eddf3d0c765119755d1bf9043af2
---

# [Shader](Shader.md).SetGlobalVectorArray

[Switch to Manual](../Manual/class-Shader.md "Go to Shader Component in the Manual")

## Declaration

```csharp
public static void SetGlobalVectorArray(string name,
Vector4[] values);
```

## Declaration

```csharp
public static void SetGlobalVectorArray(int nameID,
Vector4[] values);
```

## Declaration

```csharp
public static void SetGlobalVectorArray(string name,
List<Vector4> values);
```

## Declaration

```csharp
public static void SetGlobalVectorArray(int nameID,
List<Vector4> values);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | The name ID of the property retrieved by [Shader.PropertyToID](Shader.PropertyToID.md). |
| name | The name of the property. |

### Description

Sets a global vector array property for all shaders.

Global properties are used if a shader needs them but the material does
not have them defined (for example, if the shader does not expose them
in `Properties` block).  
  
Additional resources: [SetGlobalVector](Shader.SetGlobalVector.md).
