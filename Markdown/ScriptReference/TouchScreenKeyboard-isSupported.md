---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TouchScreenKeyboard-isSupported.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TouchScreenKeyboard-isSupported.html"
source_sha256: 146249ef2f96b9d842a8219fd490c09e9410bca0c82ae8771f778149b32a4a1d
---

# [TouchScreenKeyboard](TouchScreenKeyboard.md).isSupported

## Declaration

```csharp
public static bool isSupported;
```

### Description

Checks if on-screen keyboards are supported.

Returns true if the platform supports on-screen keyboards.  
  
**Universal Windows Platform:**On Windows Store Apps, this value is always true even if on-screen keyboards aren't supported. The on-screen keyboard may or may not appear depending on the device and configuration of Windows. The OS will only display the on-screen keyboard when it’s necessary.  
  
**Web:**On the Web platform, this value is always true even if on-screen keyboards aren't supported. The on-screen keyboard may or may not appear depending on the device and OS configuration.
