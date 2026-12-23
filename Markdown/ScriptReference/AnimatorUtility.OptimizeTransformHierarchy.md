---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AnimatorUtility.OptimizeTransformHierarchy.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AnimatorUtility.OptimizeTransformHierarchy.html"
source_sha256: 75ca70facbbd13d03136287778f7a34a88e2587fee0bdc6514a33777d3d5b0e6
---

# [AnimatorUtility](AnimatorUtility.md).OptimizeTransformHierarchy

## Declaration

```csharp
public static void OptimizeTransformHierarchy(GameObject go,
string[] exposedTransforms);
```

### Parameters

| Parameter | Description |
| --- | --- |
| go | GameObject to Optimize. |
| exposedTransforms | List of transform name to expose. |

### Description

This function will remove all transform hierarchy under GameObject, the animator will write directly transform matrices into the skin mesh matrices saving many CPU cycles.

You can optionally provide a list of transform name, this function will create a flattened hierarchy of these transform under GameObject.  
  
A call to this function at runtime will re-initialize the animator.  
  
Additional resources: [AnimatorUtility.OptimizeTransformHierarchy](AnimatorUtility.OptimizeTransformHierarchy.md), [Animator.hasTransformHierarchy](Animator-hasTransformHierarchy.md).
