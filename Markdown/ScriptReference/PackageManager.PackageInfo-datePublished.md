---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PackageManager.PackageInfo-datePublished.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PackageManager.PackageInfo-datePublished.html"
source_sha256: 2ad017e839c5d73b79afd4773170182f87fd2c3701cbfd0bd10fbe91dd32812f
---

# [PackageInfo](PackageManager.PackageInfo.md).datePublished

[Switch to Manual](../Manual/class-PackageManager.md "Go to PackageManager Component in the Manual")

## Declaration

```csharp
public Nullable<DateTime> datePublished;
```

### Description

The date and time at which the package was published.

This property only has a valid value for packages that have been downloaded from the cloud (i.e. those packages whose [PackageInfo.source](PackageManager.PackageInfo-source.md) is [PackageSource.Registry](PackageManager.PackageSource.Registry.md)). For packages from [other sources](PackageManager.PackageSource.md), the value is null.
