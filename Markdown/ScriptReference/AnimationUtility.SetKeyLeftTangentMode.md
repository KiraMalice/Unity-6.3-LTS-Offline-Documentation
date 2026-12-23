---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AnimationUtility.SetKeyLeftTangentMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AnimationUtility.SetKeyLeftTangentMode.html"
source_sha256: e73c180fb4de0f6e4ea6541ba0bbd8d587f7c38a777cdb051dd3c2d385f71384
---

# [AnimationUtility](AnimationUtility.md).SetKeyLeftTangentMode

## Declaration

```csharp
public static void SetKeyLeftTangentMode(AnimationCurve curve,
int index,
AnimationUtility.TangentMode tangentMode);
```

### Parameters

| Parameter | Description |
| --- | --- |
| curve | The curve to modify. |
| index | Keyframe index. |
| tangentMode | Tangent mode. |

### Description

Change the specified keyframe tangent mode.

The keyframe tangent mode will be used by the Curve Editor to generate tangents automatically. Changing the tangent mode here will also recalculate [Keyframe.inTangent](Keyframe-inTangent.md) and [Keyframe.outTangent](Keyframe-outTangent.md).  
  
Additional resources: [AnimationUtility.SetKeyRightTangentMode](AnimationUtility.SetKeyRightTangentMode.md), [AnimationUtility.SetKeyBroken](AnimationUtility.SetKeyBroken.md).
