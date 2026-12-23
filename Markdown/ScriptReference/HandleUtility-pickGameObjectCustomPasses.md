---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/HandleUtility-pickGameObjectCustomPasses.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/HandleUtility-pickGameObjectCustomPasses.html"
source_sha256: 49c69018a7584899b03a86679b7575d9bdfe125dd701a2b3aee9a2eac17ddd1b
---

# [HandleUtility](HandleUtility.md).pickGameObjectCustomPasses

## Declaration

```csharp

```

### Description

Subscribe to this event to add additional picking objects to the [HandleUtility.PickGameObject](HandleUtility.PickGameObject.md) method.

[PickGameObject](HandleUtility.PickGameObject.md) invokes this delegate when clicking in the [SceneView](SceneView.md).  
  
An example use case for this event would be if you are rendering meshes with [Graphics.RenderMesh](Graphics.RenderMesh.md), and would like to be able to select the GameObject that represents these meshes.
