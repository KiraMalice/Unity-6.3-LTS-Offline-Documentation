---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightTransport.RadeonRaysContext.Initialize.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightTransport.RadeonRaysContext.Initialize.html"
source_sha256: 8fb45e90b0dd8f54c9083e781bc8f646205d0c88afbc28fac445b27c4d381d99
---

# [RadeonRaysContext](LightTransport.RadeonRaysContext.md).Initialize

## Declaration

```csharp
public bool Initialize();
```

### Returns

**bool**
True if the device context was initialized successfully.

### Description

Initialize the device context.

[RadeonRaysContext](LightTransport.RadeonRaysContext.md) implements the [IDeviceContext](LightTransport.IDeviceContext.md) interface. It uses the RadeonRays SDK for intersection testing and the OpenCL 1.2 API for compute.
When initializing the context, Unity compiles the compute kernels.

```csharp
using UnityEngine.LightTransport;

using var ctx = new RadeonRaysContext();
ctx.Initialize();
```

How to initialize the context.
