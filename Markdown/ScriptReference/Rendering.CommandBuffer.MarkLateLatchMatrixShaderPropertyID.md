---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.CommandBuffer.MarkLateLatchMatrixShaderPropertyID.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.CommandBuffer.MarkLateLatchMatrixShaderPropertyID.html"
source_sha256: 0dd4c99960e54977d6f61e79ae242c2474912306c02cb4cc3fc3e182655dee44
---

# [CommandBuffer](Rendering.CommandBuffer.md).MarkLateLatchMatrixShaderPropertyID

## Declaration

```csharp
public void MarkLateLatchMatrixShaderPropertyID(Rendering.CameraLateLatchMatrixType matrixPropertyType,
int shaderPropertyID);
```

### Parameters

| Parameter | Description |
| --- | --- |
| matrixPropertyType | Camera matrix property type to be late latched. |
| shaderPropertyID | Shader property name id. |

### Description

Mark a global shader property id to be late latched. Possible shader properties include view, inverseView, viewProjection, and inverseViewProjection matrices. The Universal Render Pipeline (URP) uses this function to support late latching of shader properties. If you call this function when using built-in Unity rendering or the High-Definition Rendering Pipeline (HDRP), the results are ignored.
