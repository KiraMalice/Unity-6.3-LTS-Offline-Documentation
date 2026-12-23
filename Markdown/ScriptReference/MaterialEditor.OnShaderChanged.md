---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MaterialEditor.OnShaderChanged.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MaterialEditor.OnShaderChanged.html"
source_sha256: dc44c9a2d4cfe08a46fe566cd21b6532f84afc502be8b320e9c84859d0531879
---

# [MaterialEditor](MaterialEditor.md).OnShaderChanged

## Declaration

```csharp
protected void OnShaderChanged();
```

### Description

A callback that is invoked when a Material's Shader is changed in the Inspector.

This callback is invoked as the result of selecting a new Shader from the pop-up menu in the Inspector, or as the result of undoing or redoing actions that involved changing the Shader. It is called after a new Shader has been assigned to the Material currently in the Inspector, but before all Inspectors have been repainted (updated visually in the Editor).
