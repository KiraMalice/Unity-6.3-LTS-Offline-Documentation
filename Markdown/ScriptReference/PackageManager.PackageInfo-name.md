---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PackageManager.PackageInfo-name.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PackageManager.PackageInfo-name.html"
source_sha256: 31916aa6fdf261bbff2eabbe70b050f7668773993cb0d1666e67791becd8ec5f
---

# [PackageInfo](PackageManager.PackageInfo.md).name

[Switch to Manual](../Manual/class-PackageManager.md "Go to PackageManager Component in the Manual")

## Declaration

```csharp
public string name;
```

### Description

A read-only string property that contains the unique name of a package.

- Package names must follow the reverse domain name convention. For example, com.unity.textmeshpro.
- This property is different from [PackageInfo.displayName](PackageManager.PackageInfo-displayName.md), which is a user-facing, easy-to-read name.
- Use this property as the key identifier for package operations.
