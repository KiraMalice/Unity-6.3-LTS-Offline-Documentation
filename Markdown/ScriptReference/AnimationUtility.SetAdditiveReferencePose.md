---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AnimationUtility.SetAdditiveReferencePose.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AnimationUtility.SetAdditiveReferencePose.html"
source_sha256: 479acde63444721a968e3c4717f42571179320985a4df92e899c2f09a3241b95
---

# [AnimationUtility](AnimationUtility.md).SetAdditiveReferencePose

## Declaration

```csharp
public static void SetAdditiveReferencePose(AnimationClip clip,
AnimationClip referenceClip,
float time);
```

### Parameters

| Parameter | Description |
| --- | --- |
| clip | The animation clip to use. |
| referenceClip | The animation clip containing the reference pose. |
| time | The time that when the reference pose occurs in `referenceClip`. |

### Description

Sets the additive reference pose from `referenceClip` at `time` for animation clip `clip`.

By default, an animation clip used in an additive layer uses the pose at time 0 as its reference pose. This is a big limitation as the reference pose need to be in the played clip.  
 This function allow you to change this behaviour and use a reference pose from any clip.
