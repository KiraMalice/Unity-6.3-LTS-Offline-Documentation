---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.WebGL-enableSubmoduleStrippingCompatibility.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.WebGL-enableSubmoduleStrippingCompatibility.html"
source_sha256: 75f02b2c46823f63a20e49e891c44310163d2504adfe9aa5cae3ab6ecb6cbc16
---

# [PlayerSettings.WebGL](PlayerSettings.WebGL.md).enableSubmoduleStrippingCompatibility

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static bool enableSubmoduleStrippingCompatibility;
```

### Description

If enabled, produces a build that can be used with the submodule stripping functionality of the Web Stripping Tool package. If disabled, produces a build that is not intended to be submodule stripped. It is best to leave this option disabled whenever not using the Web Stripping Tool package, or generated code size can be adversely affected.
