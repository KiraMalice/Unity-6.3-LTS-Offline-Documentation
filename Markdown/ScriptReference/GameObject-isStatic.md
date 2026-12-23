---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GameObject-isStatic.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GameObject-isStatic.html"
source_sha256: 1ab1f9959524a990e0024c3eff6faed4939cbb725e49af4c7af9f7ec603cae20
---

# [GameObject](GameObject.md).isStatic

[Switch to Manual](../Manual/class-GameObject.md "Go to GameObject Component in the Manual")

## Declaration

```csharp
public bool isStatic;
```

### Description

Whether there are any Static Editor Flags set for the GameObject.

Returns `true` if any [StaticEditorFlags](StaticEditorFlags.md) are set. Returns `false` if no Static Editor Flags are set.  
  
Set to `true` to enable all Static Editor Flags. Set to `false` to disable all Static Editor Flags.  
  
Static Editor Flags determine which Unity systems consider a GameObject as static, and include the GameObject in their precomputations in the Unity Editor. Setting StaticEditorFlags at runtime has no effect on these systems.  
  
For more information, refer to  [Unity Manual documentation on Static Editor Flags](../Manual/StaticObjects.md).  
  
Additional resources: [StaticEditorFlags](StaticEditorFlags.md), [GameObjectUtility.SetStaticEditorFlags](GameObjectUtility.SetStaticEditorFlags.md).
