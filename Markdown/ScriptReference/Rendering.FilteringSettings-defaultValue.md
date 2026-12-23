---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.FilteringSettings-defaultValue.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.FilteringSettings-defaultValue.html"
source_sha256: 52e74c0a51437e0f1e53089a9ae774198d95d4d4853807a458b4b2b929f3ca41
---

# [FilteringSettings](Rendering.FilteringSettings.md).defaultValue

## Declaration

```csharp
public static Rendering.FilteringSettings defaultValue;
```

### Description

Creates a `FilteringSettings` struct that contains default values for all properties. With these default values, Unity does not perform any filtering.

To override values at the time that you create the struct, use the [FilteringSettings constructor](Rendering.FilteringSettings-ctor.md).  
  
This example demonstrates the syntax for creating a default `FilteringSettings` struct with default values.

```csharp
using UnityEngine;
using UnityEngine.Rendering;

public class FilteringSettingsExample
{
    public FilteringSettings CreateFilteringSettings()
    {
        // Instantiate a FilteringSettings struct with the default value
        // (i.e., perform no filtering)
        FilteringSettings defaultFilteringSettings = FilteringSettings.defaultValue;

        return defaultFilteringSettings;
    }
}
```

Additional resources: ScriptableRenderContext.DrawRenderers, [Creating a simple render loop in a custom render pipeline](../Manual/srp-creating-simple-render-loop.md).
