---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.PanelSettings-referenceDpi.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.PanelSettings-referenceDpi.html"
source_sha256: 0a829aa55a926771c9d4f517b1fad192129b822306096f1fad168de24b5d9230
---

# [PanelSettings](UIElements.PanelSettings.md).referenceDpi

## Declaration

```csharp
public float referenceDpi;
```

### Description

The DPI that the UI is designed for.

When [PanelSettings.scaleMode](UIElements.PanelSettings-scaleMode.md) is set to `ConstantPhysicalSize`, Unity compares
this value to the actual screen DPI, and scales the UI accordingly in the Game view.  
  
 If Unity cannot determine the screen DPI, it uses the [PanelSettings.fallbackDpi](UIElements.PanelSettings-fallbackDpi.md) instead.
