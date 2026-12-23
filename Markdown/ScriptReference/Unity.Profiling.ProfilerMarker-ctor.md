---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Profiling.ProfilerMarker-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Profiling.ProfilerMarker-ctor.html"
source_sha256: efc2210615150ef17803c7671ff396c1912a6f02b8fe52be60ca61b24670024f
---

# ProfilerMarker Constructor

## Declaration

```csharp
public ProfilerMarker(string name);
```

## Declaration

```csharp
public ProfilerMarker(string name,
Unity.Profiling.LowLevel.MarkerFlags flags);
```

## Declaration

```csharp
public ProfilerMarker(char* name,
int nameLen);
```

## Declaration

```csharp
public ProfilerMarker(char* name,
int nameLen,
Unity.Profiling.LowLevel.MarkerFlags flags);
```

## Declaration

```csharp
public ProfilerMarker(Unity.Profiling.ProfilerCategory category,
string name);
```

## Declaration

```csharp
public ProfilerMarker(Unity.Profiling.ProfilerCategory category,
string name,
Unity.Profiling.LowLevel.MarkerFlags flags);
```

## Declaration

```csharp
public ProfilerMarker(Unity.Profiling.ProfilerCategory category,
char* name,
int nameLen);
```

## Declaration

```csharp
public ProfilerMarker(Unity.Profiling.ProfilerCategory category,
char* name,
int nameLen,
Unity.Profiling.LowLevel.MarkerFlags flags);
```

### Parameters

| Parameter | Description |
| --- | --- |
| name | Marker name. |
| category | Profiler category. |
| nameLen | Marker name length. |
| flags | The marker flags. |

### Description

Constructs a new performance marker for code instrumentation.

Use *ProfilerMarker* to markup a piece of code for the Profiler and [Recorder](Profiling.Recorder.md).

```csharp
using Unity.Profiling;

public class MySystemClass
{
    static readonly ProfilerMarker s_PreparePerfMarker = new ProfilerMarker("MySystem.Prepare");
    static readonly ProfilerMarker s_SimulatePerfMarker = new ProfilerMarker(ProfilerCategory.Ai, "MySystem.Simulate");

    public void UpdateLogic()
    {
        s_PreparePerfMarker.Begin();
        // ...
        s_PreparePerfMarker.End();

        using (s_SimulatePerfMarker.Auto())
        {
            // ...
        }
    }
}
```
