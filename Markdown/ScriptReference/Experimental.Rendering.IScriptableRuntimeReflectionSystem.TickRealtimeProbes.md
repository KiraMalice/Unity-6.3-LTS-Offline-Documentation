---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.Rendering.IScriptableRuntimeReflectionSystem.TickRealtimeProbes.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.Rendering.IScriptableRuntimeReflectionSystem.TickRealtimeProbes.html"
source_sha256: e41e26e1f9b50227581d06fe2ed610f23f96daef3f9a3b845725bb609a4f536f
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [IScriptableRuntimeReflectionSystem](Experimental.Rendering.IScriptableRuntimeReflectionSystem.md).TickRealtimeProbes

## Declaration

```csharp
public bool TickRealtimeProbes();
```

### Returns

**bool**
Whether a reflection probe was updated.

### Description

Update the reflection probes.

The implementation of this method should update the real-time reflection probes. This is called once per frame during the offscreen camera render.  
  
If you use the built-in [ReflectionProbe](ReflectionProbe.md) component and rely on the built-in culling system (see [ScriptableCullingParameters](Rendering.ScriptableCullingParameters.md)), you must call [ReflectionProbe.UpdateCachedState](ReflectionProbe.UpdateCachedState.md) to update and provide the appropriate probe information to the culling system.
