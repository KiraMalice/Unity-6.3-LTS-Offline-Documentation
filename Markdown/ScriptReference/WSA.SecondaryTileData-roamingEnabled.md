---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/WSA.SecondaryTileData-roamingEnabled.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/WSA.SecondaryTileData-roamingEnabled.html"
source_sha256: bc4d69a92a6a9cf1c27349cafdbb9af9fe6a5d184bab740d73dc4b2ef5ab8efb
---

# [SecondaryTileData](WSA.SecondaryTileData.md).roamingEnabled

## Declaration

```csharp
public bool roamingEnabled;
```

### Description

Defines whether secondary tile is copied to another device when application is installed by the same users account.

Note: when true on Windows 8 this sets CopyOnDeployment tile option.
Defaults to true (matches the Windows 8.1 default).
