---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/tvOS.Device.SetNoBackupFlag.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/tvOS.Device.SetNoBackupFlag.html"
source_sha256: 0f8e23e674aefb6bb4fffa54920c080829f958db589b8dc3191ebae75ef11839
---

# [Device](tvOS.Device.md).SetNoBackupFlag

## Declaration

```csharp
public static void SetNoBackupFlag(string path);
```

### Description

Set file flag to be excluded from iCloud/iTunes backup.

As a side-effect, if it was located in Caches folder, it won't be deleted by OS.
