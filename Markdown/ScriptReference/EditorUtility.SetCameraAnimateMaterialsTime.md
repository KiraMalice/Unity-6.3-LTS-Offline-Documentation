---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorUtility.SetCameraAnimateMaterialsTime.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorUtility.SetCameraAnimateMaterialsTime.html"
source_sha256: 70a178daf55e7440ab947fdb0813b72fb4b5e82d2067c0c1a07b6e08213b89d8
---

# [EditorUtility](EditorUtility.md).SetCameraAnimateMaterialsTime

## Declaration

```csharp
public static void SetCameraAnimateMaterialsTime(Camera camera,
float time);
```

### Description

Sets the global time for this camera to use when rendering.

If [EditorUtility.SetCameraAnimateMaterials](EditorUtility.SetCameraAnimateMaterials.md) is true for the given [Camera](Camera.md), this is the value that will be used for the time passed through to any used shaders.  
  
Additional resources: [EditorUtility.SetCameraAnimateMaterials](EditorUtility.SetCameraAnimateMaterials.md).
