---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Analytics.AnalyticsSettings.OnRequireInBuildHandler.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Analytics.AnalyticsSettings.OnRequireInBuildHandler.html"
source_sha256: 37ff56ba4bd4f2f8dff7209de0646969738606a0d5fe47cf6a2f08c4296d522c
---

# [AnalyticsSettings](Analytics.AnalyticsSettings.md).OnRequireInBuildHandler

## Declaration

```csharp

```

### Description

Dispatches whenever a platform build starts. Use this event to enable Analytics in a platform build.

```csharp
using UnityEditor;

[InitializeOnLoad]
internal class SomeNewServiceRequiresAnalyticsDeviceStats
{
    static SomeNewServiceRequiresAnalyticsDeviceStats()
    {
        UnityEditor.Analytics.AnalyticsSettings.OnRequireInBuildHandler += () =>
        {
            return true;
        };
    }
}
```
