---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.Rendering.GraphicsStateCollection-graphicsDeviceType.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.Rendering.GraphicsStateCollection-graphicsDeviceType.html"
source_sha256: 5e4195914faba5722b2b8feb86ce960ffbb51a494d98b06cebf72523809012a5
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [GraphicsStateCollection](Experimental.Rendering.GraphicsStateCollection.md).graphicsDeviceType

## Declaration

```csharp
public Rendering.GraphicsDeviceType graphicsDeviceType;
```

### Description

The graphics device API type the collection is intended to be used with.

The same shader variant and graphics state on different graphics APIs can result in different GPU representations.
To ensure that the accurate GPU representation is created, it is recommended that a collection is prewarmed on the same graphics API that it was recorded on.
When a collection is recorded via [BeginTrace](Experimental.Rendering.GraphicsStateCollection.BeginTrace.md)/[EndTrace](Experimental.Rendering.GraphicsStateCollection.EndTrace.md), this value is set to [SystemInfo.graphicsDeviceType](SystemInfo-graphicsDeviceType.md).   
  
Additional resources: [GraphicsDeviceType](Rendering.GraphicsDeviceType.md).
