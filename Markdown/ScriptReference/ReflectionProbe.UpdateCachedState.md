---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ReflectionProbe.UpdateCachedState.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ReflectionProbe.UpdateCachedState.html"
source_sha256: f44f378a2b3599382660b55e7cb50ef611e477333f8f838179c0aa9c00ea9d6c
---

# [ReflectionProbe](ReflectionProbe.md).UpdateCachedState

[Switch to Manual](../Manual/class-ReflectionProbe.md "Go to ReflectionProbe Component in the Manual")

## Declaration

```csharp
public static void UpdateCachedState();
```

### Description

Updates the culling system with the ReflectionProbe's current state. This ensures that Unity correctly culls the ReflectionProbe during rendering if you implement your own runtime reflection system.

By default, Unity culls ReflectionProbes automatically as part of the built-in Scriptable Runtime Reflection System. However, if you implement your own reflection system, you need to call this function in your implementation of [ScriptableRuntimeReflectionSystem.TickRealtimeProbes](Experimental.Rendering.ScriptableRuntimeReflectionSystem.TickRealtimeProbes.md). Call this method once per frame and before the rendering starts to ensure Unity correctly culls ReflectionProbes during rendering.
