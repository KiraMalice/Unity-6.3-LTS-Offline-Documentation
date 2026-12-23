---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Display-activeEditorGameViewTarget.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Display-activeEditorGameViewTarget.html"
source_sha256: 83a0e3b8d1fc749f57a363fbafb6db0e51fe7992469ee4e6493f872b98ef5ad1
---

# [Display](Display.md).activeEditorGameViewTarget

## Declaration

```csharp
public static int activeEditorGameViewTarget;
```

### Description

Get the Editors active GameView display target.

Returns the last selected GameView's display target.  
  
At runtime will return -1 as there is no GameView. To get the display index at runtime you can use Display.RelativeMouseAt and look at the z value.
