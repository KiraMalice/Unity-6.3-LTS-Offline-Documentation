---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.ScriptableRenderContext.BeginScopedSubPass.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.ScriptableRenderContext.BeginScopedSubPass.html"
source_sha256: 5ab16dd0e8832d60f3435d92725f8b94de54567fde8ac156d1d68c19c68e47bd
---

# [ScriptableRenderContext](Rendering.ScriptableRenderContext.md).BeginScopedSubPass

## Declaration

```csharp
public Rendering.ScopedSubPass BeginScopedSubPass(NativeArray<int> colors,
NativeArray<int> inputs,
bool isDepthReadOnly,
bool isStencilReadOnly);
```

## Declaration

```csharp
public Rendering.ScopedSubPass BeginScopedSubPass(NativeArray<int> colors,
NativeArray<int> inputs,
bool isDepthStencilReadOnly);
```

## Declaration

```csharp
public Rendering.ScopedSubPass BeginScopedSubPass(NativeArray<int> colors,
bool isDepthReadOnly,
bool isStencilReadOnly);
```

## Declaration

```csharp
public Rendering.ScopedSubPass BeginScopedSubPass(NativeArray<int> colors,
bool isDepthStencilReadOnly);
```

### Parameters

| Parameter | Description |
| --- | --- |
| colors | Array of attachments to be used as the color render targets in this sub pass. These are specificed as indices into the array passed to [BeginRenderPass](Rendering.ScriptableRenderContext.BeginRenderPass.md). The values in the array are copied immediately. |
| inputs | Array of attachments to be used as input attachments in this sub pass. These are specificed as indices into the array passed to [BeginRenderPass](Rendering.ScriptableRenderContext.BeginRenderPass.md). The values in the array are copied immediately. |
| isDepthStencilReadOnly | If true, both depth and stencil attachments are read-only in this sub pass. Some renderers require this in order to be able to use the depth and stencil attachments as inputs. |
| isDepthReadOnly | If true, the depth attachment is read-only in this sub pass. Some renderers require this in order to be able to use the depth attachment as input. |
| isStencilReadOnly | If true, the stencil attachment is read-only in this sub pass. Some renderers require this in order to be able to use the stencil attachment as input. |

### Description

Schedules the beginning of a new sub pass within a render pass. If you call this in a using-statement, Unity executes EndSubPass automatically when exiting the using-block.
Render passes can never be standalone, they must always contain at least one sub pass. Only one sub pass can be active at any time.

This method does the same as [BeginSubPass](Rendering.ScriptableRenderContext.BeginSubPass.md), but it will return an *IDisposable* that can be used in a *using*-statement, and so it is not necesssary to manually call [EndSubPass](Rendering.ScriptableRenderContext.EndSubPass.md).  
  
Additional resources: [BeginScopedRenderPass](Rendering.ScriptableRenderContext.BeginScopedRenderPass.md).
