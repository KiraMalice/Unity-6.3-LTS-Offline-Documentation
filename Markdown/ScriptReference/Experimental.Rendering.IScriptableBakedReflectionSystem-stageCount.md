---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.Rendering.IScriptableBakedReflectionSystem-stageCount.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.Rendering.IScriptableBakedReflectionSystem-stageCount.html"
source_sha256: 571db2c0d11f0ba5848185e893b2ada1687372293988765881699c5789485c2d
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [IScriptableBakedReflectionSystem](Experimental.Rendering.IScriptableBakedReflectionSystem.md).stageCount

## Declaration

```csharp
public int stageCount;
```

### Description

Number of stages of the baking process.

When ticking the ScriptableBakedReflectionSystem (see [IScriptableBakedReflectionSystem.Tick](Experimental.Rendering.IScriptableBakedReflectionSystem.Tick.md), the current IScriptableBakedReflectionSystem is expected to bake data through stages.  
  
Your own reflection system implementation may have a different number of stages, you should set the number here.  
  
The BuiltinScriptableBakedReflectionSystem goes through 2 stages: BakeReflectionProbes, RenderRealtimeProbes.
