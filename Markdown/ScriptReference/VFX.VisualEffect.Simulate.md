---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VFX.VisualEffect.Simulate.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VFX.VisualEffect.Simulate.html"
source_sha256: f550a3fdd1e7a32985bc548c98c1bd69ae1e982bbc3f5f08461002bab7071804
---

# [VisualEffect](VFX.VisualEffect.md).Simulate

## Declaration

```csharp
public void Simulate(float stepDeltaTime,
uint stepCount);
```

### Parameters

| Parameter | Description |
| --- | --- |
| stepDeltaTime | The delta time, in seconds, the simulation applies to each step. |
| stepCount | Number of steps to proceed. |

### Description

Use this method to fast-forward the visual effect by simulating all systems for several step counts using the specified delta time.
