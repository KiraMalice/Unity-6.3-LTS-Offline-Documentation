---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AdaptivePerformance.Editor.Metadata.IAdaptivePerformanceLoaderMetadata-loaderType.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AdaptivePerformance.Editor.Metadata.IAdaptivePerformanceLoaderMetadata-loaderType.html"
source_sha256: 36d7e8a20cb12face90839d1ba37d2ad4295cf83a5675ba42ff0bf6472071952
---

# [IAdaptivePerformanceLoaderMetadata](AdaptivePerformance.Editor.Metadata.IAdaptivePerformanceLoaderMetadata.md).loaderType

## Declaration

```csharp
public string loaderType;
```

### Description

The full type name for this loader. This is used to allow management to find and
create instances of supported loaders for your package.  
  
 When your package is first installed, the Adaptive Performance Provider Management system will
use this information to create instances of your loaders in Assets/Adaptive Performance/Loaders.
