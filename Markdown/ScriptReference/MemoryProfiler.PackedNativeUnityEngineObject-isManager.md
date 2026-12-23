---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MemoryProfiler.PackedNativeUnityEngineObject-isManager.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MemoryProfiler.PackedNativeUnityEngineObject-isManager.html"
source_sha256: 45c1490a20882b3813fe6b99a4fee0bed6de23cd6120d8d73b1c7b38ac66e059
---

**Method group is Obsolete**

# [PackedNativeUnityEngineObject](MemoryProfiler.PackedNativeUnityEngineObject.md).isManager

## Declaration

```csharp
Obsolete 

public bool isManager;
```

### Description

Is this native object an internal Unity manager object?

Unity has several global manager objects that will never be unloaded, and that can keep other objects alive. This property describes if this is such a global manager object.
