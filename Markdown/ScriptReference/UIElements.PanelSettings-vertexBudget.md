---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.PanelSettings-vertexBudget.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.PanelSettings-vertexBudget.html"
source_sha256: 12f940e51fe8369c483944a19070a0a0fde3b8d9e614d510fc3f69533d12f3b8
---

# [PanelSettings](UIElements.PanelSettings.md).vertexBudget

## Declaration

```csharp
public uint vertexBudget;
```

### Description

The expected number of vertices that will be used by this panel.

A value of 0 means that the UI renderer will use its own default.
If this hint is set too high, extra CPU and GPU memory may be allocated without actually being used.
If set too low, more vertex buffers may be required, which may increase the number of draw calls and hinder performance.
Changing this setting after initialization should be avoided because it resets the UI renderer.
