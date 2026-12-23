---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.ScriptableRenderContext.BeginSubPass.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.ScriptableRenderContext.BeginSubPass.html"
source_sha256: b3399ad296f3155ea3acb53f412ff6999020b9d15d1bb15e1c97e43f585e3e87
---

# [ScriptableRenderContext](Rendering.ScriptableRenderContext.md).BeginSubPass

## Declaration

```csharp
public void BeginSubPass(NativeArray<int> colors,
NativeArray<int> inputs,
bool isDepthReadOnly,
bool isStencilReadOnly);
```

## Declaration

```csharp
public void BeginSubPass(NativeArray<int> colors,
NativeArray<int> inputs,
bool isDepthStencilReadOnly);
```

## Declaration

```csharp
public void BeginSubPass(NativeArray<int> colors,
bool isDepthReadOnly,
bool isStencilReadOnly);
```

## Declaration

```csharp
public void BeginSubPass(NativeArray<int> colors,
bool isDepthStencilReadOnly);
```

### Parameters

| Parameter | Description |
| --- | --- |
| colors | Array of attachments to be used as the color render targets in this sub pass. These are specificed as indices into the array passed to [BeginRenderPass](Rendering.ScriptableRenderContext.BeginRenderPass.md). |
| inputs | Array of attachments to be used as input attachments in this sub pass. These are specificed as indices into the array passed to [BeginRenderPass](Rendering.ScriptableRenderContext.BeginRenderPass.md). |
| isDepthStencilReadOnly | If true, both depth and stencil attachments are read-only in this sub pass. Some renderers require this in order to be able to use the depth and stencil attachments as inputs. |
| isDepthReadOnly | If true, the depth attachment is read-only in this sub pass. Some renderers require this in order to be able to use the depth attachment as input. |
| isStencilReadOnly | If true, the stencil attachment is read-only in this sub pass. Some renderers require this in order to be able to use the stencil attachment as input. |

### Description

Schedules the beginning of a new sub pass within a render pass. Render passes can never be standalone, they must always contain at least one sub pass. Only one sub pass can be active at any time.

Additional resources: [EndSubPass](Rendering.ScriptableRenderContext.EndSubPass.md), [BeginRenderPass](Rendering.ScriptableRenderContext.BeginRenderPass.md), [BeginScopedSubPass](Rendering.ScriptableRenderContext.BeginScopedSubPass.md), [BeginScopedRenderPass](Rendering.ScriptableRenderContext.BeginScopedRenderPass.md).
