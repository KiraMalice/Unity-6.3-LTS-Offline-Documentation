---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.Rendering.IScriptableRuntimeReflectionSystem.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.Rendering.IScriptableRuntimeReflectionSystem.html"
source_sha256: 18ff4c40a5341c032a7831019f953fa26c500155090dd5aab7a35c4f806d4d19
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# IScriptableRuntimeReflectionSystem

interface in
UnityEngine.Experimental.Rendering

## Declaration

```csharp

```

### Description

Defines the required members for a Runtime Reflection Systems.

You can use the empty implementation as base class, see [ScriptableRuntimeReflectionSystem](Experimental.Rendering.ScriptableRuntimeReflectionSystem.md).

```csharp
using System.Collections.Generic;
using UnityEngine;
using UnityEngine.Experimental.Rendering;

abstract class CustomRuntimeReflectionSystem : IScriptableRuntimeReflectionSystem
{
    List<ReflectionProbe> m_RealtimeReflectionProbes = new List<ReflectionProbe>();
    List<RenderTexture> m_RealtimeReflectionProbeTargets = new List<RenderTexture>();

    public bool TickRealtimeProbes()
    {
        for (int i = 0, c = m_RealtimeReflectionProbes.Count; i < c; ++i)
        {
            var probe = m_RealtimeReflectionProbes[i];
            var target = m_RealtimeReflectionProbeTargets[i];

            RenderProbe(probe, target);

            probe.realtimeTexture = target;
        }

        return true;
    }

    protected abstract void RenderProbe(ReflectionProbe probe, RenderTexture target);
    public abstract void Dispose();
}
```

### Public Methods

| Method | Description |
| --- | --- |
| [TickRealtimeProbes](Experimental.Rendering.IScriptableRuntimeReflectionSystem.TickRealtimeProbes.md) | Update the reflection probes. |
