---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AdaptivePerformance.Editor.Metadata.IAdaptivePerformancePackage.PopulateNewSettingsInstance.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AdaptivePerformance.Editor.Metadata.IAdaptivePerformancePackage.PopulateNewSettingsInstance.html"
source_sha256: 8dd39c84ae912aa9a5b002174742520370e068fbad080bddcb5a15064855258d
---

# [IAdaptivePerformancePackage](AdaptivePerformance.Editor.Metadata.IAdaptivePerformancePackage.md).PopulateNewSettingsInstance

## Declaration

```csharp
public bool PopulateNewSettingsInstance(ScriptableObject obj);
```

### Parameters

| Parameter | Description |
| --- | --- |
| obj | ScriptableObject instance that represents an instance of the settings type provided by [IAdaptivePerformancePackageMetadata.settingsType](AdaptivePerformance.Editor.Metadata.IAdaptivePerformancePackageMetadata-settingsType.md). |

### Returns

**bool**
True if the operation succeeded, false if not. If implementation is empty, just return true.

### Description

Allows the package to configure new settings passed in.
