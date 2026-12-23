---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.RuntimePanelUtils.ResetDynamicAtlas.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.RuntimePanelUtils.ResetDynamicAtlas.html"
source_sha256: f88c2da6c8d6f2ee88f1036707ea93e37e347a47fd19243be44c3a345e41d123
---

# [RuntimePanelUtils](UIElements.RuntimePanelUtils.md).ResetDynamicAtlas

## Declaration

```csharp
public static void ResetDynamicAtlas(UIElements.IPanel panel);
```

### Description

Resets the dynamic atlas of the panel.

Call this method to force a defragmentation of the atlas, which might reduce GPU memory usage.
Use sparingly: the meshes and rendering commands of all textured elements will be released and will need to be regenerated.
