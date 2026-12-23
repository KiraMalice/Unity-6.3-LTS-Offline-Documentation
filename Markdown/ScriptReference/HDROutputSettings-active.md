---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/HDROutputSettings-active.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/HDROutputSettings-active.html"
source_sha256: d1a6e4656325fe2a7386151006a48c1cfb5aeace64b37b544edca4df0711d9a1
---

# [HDROutputSettings](HDROutputSettings.md).active

## Declaration

```csharp
public bool active;
```

### Description

Describes whether HDR output is currently active on the display. It is `true` if this is the case, and @@false@ otherwise.

The value of this poperty can change at runtime as a consequence of calling [HDROutputSettings.RequestHDRModeChange](HDROutputSettings.RequestHDRModeChange.md). It is also possible that Unity can alter this value at runtime when responding to system or application level events.
