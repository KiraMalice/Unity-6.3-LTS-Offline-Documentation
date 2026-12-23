---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GameObject-activeSelf.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GameObject-activeSelf.html"
source_sha256: daa5fe6b65a3e62d8e3d2d4e196a5a6a265026bd0c7edddd0ac55e5cb672ed4e
---

# [GameObject](GameObject.md).activeSelf

[Switch to Manual](../Manual/class-GameObject.md "Go to GameObject Component in the Manual")

## Declaration

```csharp
public bool activeSelf;
```

### Description

The local active state of the GameObject. True if active, false if inactive. (Read Only)

The local active state of this GameObject, which is set using [GameObject.SetActive](GameObject.SetActive.md). A locally active GameObject may still be inactive in the scene hierarchy because a parent is not active. Use
[GameObject.activeInHierarchy](GameObject-activeInHierarchy.md) if you want to check if the GameObject is actually treated as
active in the Scene.  
  
Additional resources: [GameObject.SetActive](GameObject.SetActive.md), [GameObject.activeInHierarchy](GameObject-activeInHierarchy.md).
