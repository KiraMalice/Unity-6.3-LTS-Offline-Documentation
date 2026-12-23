---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/iOS.Device.SetNoBackupFlag.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/iOS.Device.SetNoBackupFlag.html"
source_sha256: e6f59cb6eb4e674f5ed40fd87586b2f2ad00fba0a25c141f9b748ad08d7a25e5
---

# [Device](iOS.Device.md).SetNoBackupFlag

## Declaration

```csharp
public static void SetNoBackupFlag(string path);
```

### Description

Set file flag to be excluded from iCloud/iTunes backup. This uses [NSURLIsExcludedFromBackupKey](https://developer.apple.com/documentation/foundation/nsurlisexcludedfrombackupkey). Note that you should set this property each time you save a file.
