---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Build.Reporting.BuildReport-strippingInfo.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Build.Reporting.BuildReport-strippingInfo.html"
source_sha256: c88285ea241ebb78ba1c4c7e74baae8df766a728531bf2a12506bcea9c3cb3a9
---

# [BuildReport](Build.Reporting.BuildReport.md).strippingInfo

## Declaration

```csharp
public Build.Reporting.StrippingInfo strippingInfo;
```

### Description

The [StrippingInfo](Build.Reporting.StrippingInfo.md) object for the build.

The StrippingInfo object contains information about which native code modules in the engine are still present in the build, and the reasons why they are still present.  
  
This is only available when building for platforms that support code stripping. When building for other platforms, this property will be null.
