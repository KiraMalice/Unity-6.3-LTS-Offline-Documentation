---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.ScriptableRenderContext.CreateSkyboxRendererList.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.ScriptableRenderContext.CreateSkyboxRendererList.html"
source_sha256: 11d95c931c73c52ff4e30aa56c195453ea5a0d9ad954c869388615eb47a8bb39
---

# [ScriptableRenderContext](Rendering.ScriptableRenderContext.md).CreateSkyboxRendererList

## Declaration

```csharp
public Rendering.RendererList CreateSkyboxRendererList(Camera camera);
```

## Declaration

```csharp
public Rendering.RendererList CreateSkyboxRendererList(Camera camera,
Matrix4x4 projectionMatrix,
Matrix4x4 viewMatrix);
```

## Declaration

```csharp
public Rendering.RendererList CreateSkyboxRendererList(Camera camera,
Matrix4x4 projectionMatrixL,
Matrix4x4 viewMatrixL,
Matrix4x4 projectionMatrixR,
Matrix4x4 viewMatrixR);
```

### Parameters

| Parameter | Description |
| --- | --- |
| camera | The camera that is used for rendering the skybox. |
| projectionMatrix | The projection matrix used during XR rendering of the skybox. |
| viewMatrix | The view matrix used during XR rendering of the skybox. |
| projectionMatrixL | The left eye projection matrix used during Legacy single pass XR rendering of the skybox. |
| viewMatrixL | The left eye view matrix used during Legacy single pass XR rendering of the skybox. |
| projectionMatrixR | The right eye projection matrix used during Legacy single pass XR rendering of the skybox. |
| viewMatrixR | The right eye view matrix used during Legacy single pass XR rendering of the skybox. |

### Returns

**RendererList**
Returns a new RendererList based on the settings you pass in.

### Description

Creates a new skybox [RendererList](Rendering.RendererList.md).

A [RendererList](Rendering.RendererList.md) represents a set of draw commands. To draw the skybox in a RendererList, add the [CommandBuffer.DrawRendererList](Rendering.CommandBuffer.DrawRendererList.md) command to a [CommandBuffer](Rendering.CommandBuffer.md).
