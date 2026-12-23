---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TouchScreenKeyboard.Android-consumesOutsideTouches.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TouchScreenKeyboard.Android-consumesOutsideTouches.html"
source_sha256: 999f615c5fb16476c20301ddac8904c12c8a2b2182fb1ae5865fbbae4b1df0e1
---

**Method group is Obsolete**

# [TouchScreenKeyboard.Android](TouchScreenKeyboard.Android.md).consumesOutsideTouches

## Declaration

```csharp
Obsolete 

public static bool consumesOutsideTouches;
```

### Description

Indicates whether the keyboard consumes screen touches outside the visible keyboard area.

Deprecated: In future versions Unity will always process touch input outside of the on-screen keyboard.
This is relevant when the on-screen keyboard is visible. When `true`, Unity ignores touch input outside of the on-screen keyboard area. When `false`, Unity processes touch input outside of the on-screen keyboard area as it would do if the keyboard wasn't on-screen.  
  
The default value is `false`.
