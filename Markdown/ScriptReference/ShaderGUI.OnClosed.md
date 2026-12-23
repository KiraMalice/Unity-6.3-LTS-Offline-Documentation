---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ShaderGUI.OnClosed.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ShaderGUI.OnClosed.html"
source_sha256: d6d4ba2b0b9dfca7d34ddbc79e4db3563e99bce8942dc966730be4eb7d7d73f2
---

# [ShaderGUI](ShaderGUI.md).OnClosed

## Declaration

```csharp
public void OnClosed(Material material);
```

### Description

This method is called when the ShaderGUI is being closed.

A common reason for this is when a new shader is assigned to a material. The callback is called immediately before the new shader is assigned.
