---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Profiling.ProfilerMarker.AutoScope.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Profiling.ProfilerMarker.AutoScope.html"
source_sha256: 0e78c74448d6a3669a030f913a85ce06a44ec1fe234b63a032b95137dbc5ff15
---

# Auto(string)

## Declaration

```csharp

```

### Parameters

| Parameter | Description |
| --- | --- |
| metadata | Additional contextual data for the marker |

### Description

Helper IDisposable struct for use with [ProfilerMarker.Auto](Unity.Profiling.ProfilerMarker.Auto.md).

Use [ProfilerMarker.Auto](Unity.Profiling.ProfilerMarker.Auto.md) to enclose a piece of code you want to profile in *using* statement. Constructor of *AutoScope* calls [ProfilerMarker.Begin](Unity.Profiling.ProfilerMarker.Begin.md) and *Dispose* method - [ProfilerMarker.Begin](Unity.Profiling.ProfilerMarker.Begin.md).

```csharp
using Unity.Profiling;

public class MySystemClass
{
    ProfilerMarker simulatePerfMarker = new ProfilerMarker("MySystem.Simulate");

    public void UpdateLogic()
    {
        using (simulatePerfMarker.Auto())
        {
            // ...
        }
    }
}
```
