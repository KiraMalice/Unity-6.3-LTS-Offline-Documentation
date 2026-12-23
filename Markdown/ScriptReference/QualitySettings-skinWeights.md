---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/QualitySettings-skinWeights.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/QualitySettings-skinWeights.html"
source_sha256: bd2d000d72ff203415a892926d19e72a542628c73551af4635e9f97a748f7a87
---

# [QualitySettings](QualitySettings.md).skinWeights

[Switch to Manual](../Manual/class-QualitySettings.md "Go to QualitySettings Component in the Manual")

## Declaration

```csharp
public static SkinWeights skinWeights;
```

### Description

The maximum number of bones per vertex that are taken into account during skinning, for all meshes in the project.

The value can be either One Bone, Two Bones, Four Bones or Auto. Note that higher bone counts may have a performance cost, especially above 4 bones per vertex.  
  
This setting does not change the underlying mesh data; it only affects the number of bone weights that Unity uses when performing skinning. This means that a mesh can have bone weight data that is unused due to this setting. You can change this value at runtime.  
  
You can set this value for a single mesh using [SkinnedMeshRenderer.quality](SkinnedMeshRenderer-quality.md). You can set the maximum number of bone weights that mesh data stores for a single vertex using [ModelImporter.maxBonesPerVertex](ModelImporter-maxBonesPerVertex.md).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        // Set skin weights to one bone for all Meshes
        QualitySettings.skinWeights = SkinWeights.OneBone;
    }
}
```

Additional resources: [ModelImporter.maxBonesPerVertex](ModelImporter-maxBonesPerVertex.md), [ModelImporter.minBoneWeight](ModelImporter-minBoneWeight.md), [ModelImporter.skinWeights](ModelImporter-skinWeights.md), [SkinnedMeshRenderer.quality](SkinnedMeshRenderer-quality.md), [BoneWeight](BoneWeight.md), [BoneWeight1](BoneWeight1.md).
