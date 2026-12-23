---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/iOS.Device-wantsSoftwareDimming.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/iOS.Device-wantsSoftwareDimming.html"
source_sha256: ffacddb45022a19822f9408fe3f1b4d9eec06f9f3e9481577e0785a309fd7443
---

# [Device](iOS.Device.md).wantsSoftwareDimming

## Declaration

```csharp
public static bool wantsSoftwareDimming;
```

### Description

Indicates whether the screen may be dimmed lower than the hardware is normally capable of by emulating it in software.

This property changes the scale used by [Screen.brightness]. It's value should be set before attempting to change the Screen.brightness. Enabling it may cause a negative effect on performance.
