---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.RuntimePanelUtils.ResetRenderer.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.RuntimePanelUtils.ResetRenderer.html"
source_sha256: c0b15f85e8916553544e4298944d359a187f8a7de5a2434df213b04764c91441
---

# [RuntimePanelUtils](UIElements.RuntimePanelUtils.md).ResetRenderer

## Declaration

```csharp
public static void ResetRenderer(UIElements.IPanel panel);
```

### Description

Resets the renderer of the panel. Releases all meshes, rendering commands, and pools owned by the renderer.

Call this method to force a defragmentation and reordering of mesh memory. This can potentially
reduce draw calls and memory usage. Use sparingly, such as during Scene loading or for testing.
