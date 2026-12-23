---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.IAnimationJob.ProcessRootMotion.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.IAnimationJob.ProcessRootMotion.html"
source_sha256: 0bca036577550b531791331f0120460a52236bf3d97feac08976044dcc764b21
---

# [IAnimationJob](Animations.IAnimationJob.md).ProcessRootMotion

## Declaration

```csharp
public void ProcessRootMotion(Animations.AnimationStream stream);
```

### Parameters

| Parameter | Description |
| --- | --- |
| stream | The animation stream to work on. |

### Description

Defines what to do when processing the root motion.

This method is called before [IAnimationJob.ProcessAnimation](Animations.IAnimationJob.ProcessAnimation.md).
