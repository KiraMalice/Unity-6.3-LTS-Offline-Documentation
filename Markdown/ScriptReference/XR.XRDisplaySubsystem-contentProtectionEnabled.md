---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.XRDisplaySubsystem-contentProtectionEnabled.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.XRDisplaySubsystem-contentProtectionEnabled.html"
source_sha256: d246e7b44e38674c31b2ca024f33dbc419c18f09b011a52b010b163e9197e8bb
---

# [XRDisplaySubsystem](XR.XRDisplaySubsystem.md).contentProtectionEnabled

## Declaration

```csharp
public bool contentProtectionEnabled;
```

### Description

Sets or gets the state of content protection for the current active provider.  
  
 For most providers, content protection allows you to use write only textures for rendering. This stops the ability for apps to read textures from the graphics card and view/record images that may be protected in some way.
