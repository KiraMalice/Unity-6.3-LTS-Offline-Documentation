---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Graphics.SetRandomWriteTarget.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Graphics.SetRandomWriteTarget.html"
source_sha256: 6e4320b2206262e83a203c0f8e36d416d1d55cd27ad67992e3191d6552d50c49
---

# [Graphics](Graphics.md).SetRandomWriteTarget

## Declaration

```csharp
public static void SetRandomWriteTarget(int index,
ComputeBuffer uav,
bool preserveCounterValue = false);
```

## Declaration

```csharp
public static void SetRandomWriteTarget(int index,
GraphicsBuffer uav,
bool preserveCounterValue = false);
```

## Declaration

```csharp
public static void SetRandomWriteTarget(int index,
RenderTexture uav);
```

### Parameters

| Parameter | Description |
| --- | --- |
| index | The index of the random write target. |
| uav | Buffer or texture to set as the write target. |
| preserveCounterValue | Whether to leave the append/consume counter value unchanged. |

### Description

Set random write target for [Shader Model 4.5](../Manual/SL-ShaderCompileTargets.md) level pixel shaders.

Shader Model 4.5 and above level pixel shaders can write into arbitrary locations of some textures and buffers, called "unordered access views" (UAV) in [UsingDX11GL3Features](../Manual/UsingDX11GL3Features.md). These "random write" targets are set similarly to how multiple render targets are set. You can either use a [RenderTexture](RenderTexture.md) with `enableRandomWrite` flag set, or a [ComputeBuffer](ComputeBuffer.md) as target.  
  
Offset the index value given to `SetRandomWriteTarget` by adding the number of render targets used. This value might not correspond exactly to the fixed register index set in the shaders as the UAV indexing value can vary between different platforms. Refer to the platform-specific documentation for details of these differences. On DX11, the first valid UAV index is the number of active render targets, so in the common case of a single render target, the UAV indexing will start from 1. Platforms using automatically translated HLSL shaders will match this behavior, however, with hand-written GLSL shaders the indexes will match the bindings.  
  
When setting a [ComputeBuffer](ComputeBuffer.md), the `preserveCounterValue` parameter indicates whether to leave the counter value unchanged, or reset it to 0 (the default behaviour).  
  
The targets stay set until you manually clear them with [ClearRandomWriteTargets](Graphics.ClearRandomWriteTargets.md). It is best practice to call ClearRandomWriteTargets after your rendering is complete. If you do not do this, rendering issues can occur and some built-in Unity rendering passes may crash.  
  
Additional resources: [RenderTexture.enableRandomWrite](RenderTexture-enableRandomWrite.md), [ComputeBuffer](ComputeBuffer.md), [ComputeBuffer.SetCounterValue](ComputeBuffer.SetCounterValue.md), [UsingDX11GL3Features](../Manual/UsingDX11GL3Features.md).
