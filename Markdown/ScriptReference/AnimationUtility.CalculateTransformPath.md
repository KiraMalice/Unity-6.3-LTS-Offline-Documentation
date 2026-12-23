---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AnimationUtility.CalculateTransformPath.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AnimationUtility.CalculateTransformPath.html"
source_sha256: 558daa2dd197f143261266a5e896087bbea42ed3a11d2da1775b9da411a2bef1
---

# [AnimationUtility](AnimationUtility.md).CalculateTransformPath

## Declaration

```csharp
public static string CalculateTransformPath(Transform targetTransform,
Transform root);
```

### Returns

**string**
Returns a string that represents the path from the root Transform to the target Transform.

### Description

Retrieves the path from the root Transform to the target Transform.

The root Transform does not need to be an actual root, but it must be higher in the hierarchy than the target Transform. The target and root may also be the same Transform.
