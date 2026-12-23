---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.Rendering.GraphicsStateCollection-runtimePlatform.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.Rendering.GraphicsStateCollection-runtimePlatform.html"
source_sha256: f97a2bd68d94d67a85960cc37869cb57dfd7e6aa37d35eb1b39d7e5c1149f334
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [GraphicsStateCollection](Experimental.Rendering.GraphicsStateCollection.md).runtimePlatform

## Declaration

```csharp
public RuntimePlatform runtimePlatform;
```

### Description

The platform that the collection is intended to be used with.

The same shader variant and graphics state on different platforms can result in different GPU representations.
To ensure that the accurate GPU representation is created, it is recommended that a collection is prewarmed on the same platform that it was recorded on.
When a collection is recorded via [BeginTrace](Experimental.Rendering.GraphicsStateCollection.BeginTrace.md)/[EndTrace](Experimental.Rendering.GraphicsStateCollection.EndTrace.md), this value is set to [Application.platform](Application-platform.md).   
  
Additional resources: [RuntimePlatform](RuntimePlatform.md).
