---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SystemInfo-supportsGraphicsFence.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SystemInfo-supportsGraphicsFence.html"
source_sha256: aa44dc7cc6be6901dd08e6df50511e18c9efdacf3e2c1335b1efec8fff32e190
---

# [SystemInfo](SystemInfo.md).supportsGraphicsFence

## Declaration

```csharp
public static bool supportsGraphicsFence;
```

### Description

`true` if the platform supports GraphicsFences, otherwise `false`.

Graphics fences are supported on all platforms that support [compute shaders](../Manual/class-ComputeShader.md).  
  
A value of true doesn't mean that a [GraphicsFence](Rendering.GraphicsFence.md) works on every platform. [Graphics.CreateGraphicsFence](Graphics.CreateGraphicsFence.md) and [CommandBuffer.CreateGraphicsFence](Rendering.CommandBuffer.CreateGraphicsFence.md) create an [GraphicsFenceType.AsyncQueueSynchronisation](Rendering.GraphicsFenceType.AsyncQueueSynchronisation.md) fence. That type synchronizes with the async compute queue, so it also requires [SystemInfo.supportsAsyncCompute](SystemInfo-supportsAsyncCompute.md). When this property is true and [SystemInfo.supportsAsyncCompute](SystemInfo-supportsAsyncCompute.md) is false, reading [GraphicsFence.passed](Rendering.GraphicsFence-passed.md) on that fence throws a `NotSupportedException`.
