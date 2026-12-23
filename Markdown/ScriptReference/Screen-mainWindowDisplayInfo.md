---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Screen-mainWindowDisplayInfo.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Screen-mainWindowDisplayInfo.html"
source_sha256: 7189a1b459a19a97e33ddc45814e48074aaa36bb62d42d266fc9c16b23000016
---

# [Screen](Screen.md).mainWindowDisplayInfo

## Declaration

```csharp
public static DisplayInfo mainWindowDisplayInfo;
```

### Description

The display information associated with the display that the main application window is on.

This API does not allocate managed memory outside of the Editor. You can access this property without generating garbage or triggering the garbage collector. It is only supported on Linux, macOS and Windows Standalone.
