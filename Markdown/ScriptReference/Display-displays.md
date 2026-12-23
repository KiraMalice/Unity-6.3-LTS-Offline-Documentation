---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Display-displays.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Display-displays.html"
source_sha256: af74928574e433518a0ddc83784ff0399317260009894451e420164ab4ee58f9
---

# [Display](Display.md).displays

## Declaration

```csharp
public static Display[] displays;
```

### Description

The list of connected displays.

In a built application, Unity populates this list when the application starts. It always contains at least one (main) display.  
  
In the Unity Editor, `displays` is not supported; `displays.Length` always has a value of 1, regardless of how many displays you have connected.  
  
Additional resources: [Display.main](Display-main.md).
