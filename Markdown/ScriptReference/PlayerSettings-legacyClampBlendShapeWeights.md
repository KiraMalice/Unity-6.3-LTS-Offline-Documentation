---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings-legacyClampBlendShapeWeights.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings-legacyClampBlendShapeWeights.html"
source_sha256: 5568745c4fc51bce1536801b6b95fa833f1a347c02fae17e9dc26e8ded6051bb
---

# [PlayerSettings](PlayerSettings.md).legacyClampBlendShapeWeights

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static bool legacyClampBlendShapeWeights;
```

### Description

Defines whether the BlendShape weight range in SkinnedMeshRenderers is clamped.

If set to true, the range of BlendShape weights in SkinnedMeshRenderers will be clamped, otherwise BlendShape weights can take any value.  
  
The weight of a BlendShape represents how much the Mesh has been blended (or morphed) from its original shape to a target BlendShape (another Mesh containing the same topology, but with different vertex positions than the original). The BlendShape weight range includes values between the minimum and the maximum weights defined in the model.
