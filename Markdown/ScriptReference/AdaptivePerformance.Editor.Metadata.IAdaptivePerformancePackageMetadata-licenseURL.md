---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AdaptivePerformance.Editor.Metadata.IAdaptivePerformancePackageMetadata-licenseURL.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AdaptivePerformance.Editor.Metadata.IAdaptivePerformancePackageMetadata-licenseURL.html"
source_sha256: 85f78061d7678540613601ce2fa0559fb20cd1bf9ce82a4e643bb02c8111a70a
---

# [IAdaptivePerformancePackageMetadata](AdaptivePerformance.Editor.Metadata.IAdaptivePerformancePackageMetadata.md).licenseURL

## Declaration

```csharp
public string licenseURL;
```

### Description

The full URL for the license for your package.  
  
 The full URL is used to inform the user that a separate package license exists. Must point to the same
license as the one in the `package.json` file which displays in the provider list. The user accepts the license
by installing the provider.
