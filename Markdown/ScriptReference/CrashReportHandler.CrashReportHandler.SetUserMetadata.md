---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/CrashReportHandler.CrashReportHandler.SetUserMetadata.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/CrashReportHandler.CrashReportHandler.SetUserMetadata.html"
source_sha256: 394a0c935ac1feec012c4a088a9ae5eadcd2c042b650cd87dbd523409e588965
---

# [CrashReportHandler](CrashReportHandler.CrashReportHandler.md).SetUserMetadata

## Declaration

```csharp
public static void SetUserMetadata(string key,
string value);
```

### Description

Set a custom metadata key-value pair to be included with crash reports.

Set a value to null to clear a key.  
  
Keys are limited to 255 characters and values to 1024 characters, and there is a limit of 64 key-value pairs. SetUserMetadata throws a System.ArgumentException if you attempt to exceed these limits.
