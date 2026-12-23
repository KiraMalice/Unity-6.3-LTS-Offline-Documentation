---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.WSA-syncCapabilities.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.WSA-syncCapabilities.html"
source_sha256: 08fbae7d489b1dbb7074933fe57395659b3a41f603bb541bcdb47c7f65b5cc9d
---

# [PlayerSettings.WSA](PlayerSettings.WSA.md).syncCapabilities

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static bool syncCapabilities;
```

### Description

Sync the Capabilities set in the Unity Editor to the AppXManifest

Enable this property to synchronize the 'Capabilities' section of the AppXManifest file with the Unity Editor's configured settings. Existing manifests will have this section updated, resulting in the overwrite of any custom modifications made to the 'Capabilities' section."
