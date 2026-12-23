---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GL.GetGPUProjectionMatrix.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GL.GetGPUProjectionMatrix.html"
source_sha256: 998bbfa34a9ad145deccd88fbe71a93437155f194e64282f1e33bdf9348a6a72
---

# [GL](GL.md).GetGPUProjectionMatrix

## Declaration

```csharp
public static Matrix4x4 GetGPUProjectionMatrix(Matrix4x4 proj,
bool renderIntoTexture);
```

### Parameters

| Parameter | Description |
| --- | --- |
| proj | Source projection matrix. |
| renderIntoTexture | Will this projection be used for rendering into a RenderTexture? |

### Returns

**Matrix4x4**
Adjusted projection matrix for the current graphics API.

### Description

Compute GPU projection matrix from camera's projection matrix.

In Unity, projection matrices follow OpenGL convention. However on some platforms they
have to be transformed a bit to match the native API requirements. Use this function
to calculate how the final projection matrix will be like. The value will match what
comes as `UNITY_MATRIX_P` matrix in a shader.  
  
The `renderIntoTexture` value should be set to true if you intend to render into a
[RenderTexture](RenderTexture.md) with this projection matrix. On some platforms it affects how
the final matrix will look like.  
  
Additional resources: [Camera.projectionMatrix](Camera-projectionMatrix.md), [Matrix4x4.Perspective](Matrix4x4.Perspective.md), [Platform differences](../Manual/SL-PlatformDifferences.md), [Built-in shader variables](../Manual/SL-UnityShaderVariables.md).
