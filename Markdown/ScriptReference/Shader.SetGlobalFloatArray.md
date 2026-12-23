---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Shader.SetGlobalFloatArray.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Shader.SetGlobalFloatArray.html"
source_sha256: 26cdb8763771e99f61ba5681f352fc034f90e6cdd84c2cb686c9885f69d965a6
---

# [Shader](Shader.md).SetGlobalFloatArray

[Switch to Manual](../Manual/class-Shader.md "Go to Shader Component in the Manual")

## Declaration

```csharp
public static void SetGlobalFloatArray(string name,
float[] values);
```

## Declaration

```csharp
public static void SetGlobalFloatArray(int nameID,
float[] values);
```

## Declaration

```csharp
public static void SetGlobalFloatArray(string name,
List<float> values);
```

## Declaration

```csharp
public static void SetGlobalFloatArray(int nameID,
List<float> values);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | The name ID of the property retrieved by [Shader.PropertyToID](Shader.PropertyToID.md). |
| name | The name of the property. |

### Description

Sets a global float array property for all shaders.

Global properties are used if a shader needs them but the material does
not have them defined (for example, if the shader does not expose them
in `Properties` block).  
  
Additional resources: [SetGlobalFloat](Shader.SetGlobalFloat.md).
