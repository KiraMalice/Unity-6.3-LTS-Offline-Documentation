---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.Rendering.ScriptableRuntimeReflectionSystem.TickRealtimeProbes.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.Rendering.ScriptableRuntimeReflectionSystem.TickRealtimeProbes.html"
source_sha256: 05e9320914a1241834d1f17f3687988b7636a05b6da658787690edaf574dc8ad
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [ScriptableRuntimeReflectionSystem](Experimental.Rendering.ScriptableRuntimeReflectionSystem.md).TickRealtimeProbes

## Declaration

```csharp
public bool TickRealtimeProbes();
```

### Returns

**bool**
Whether a reflection probe was updated.

### Description

Update the reflection probes.

Does nothing.  
  
Override this method to update the real-time reflection probes. See [IScriptableRuntimeReflectionSystem](Experimental.Rendering.IScriptableRuntimeReflectionSystem.md).
