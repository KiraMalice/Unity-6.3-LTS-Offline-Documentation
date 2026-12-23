---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PackageManager.PackageInfo-packageId.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PackageManager.PackageInfo-packageId.html"
source_sha256: 102a3291714d1b036ee447e0e56306bfd1dc7609c556b5a57c0e37d337938ff0
---

# [PackageInfo](PackageManager.PackageInfo.md).packageId

[Switch to Manual](../Manual/class-PackageManager.md "Go to PackageManager Component in the Manual")

## Declaration

```csharp
public string packageId;
```

### Description

A read-only string property that provides the full package identifier, including the package name and version. For example, "com.unity.textmeshpro@3.0.6".

- Combines package name and version with the '@' separator.
- Used for exact package identification.
- Useful for package installation and version tracking.
- Format matches package manifest entries.
