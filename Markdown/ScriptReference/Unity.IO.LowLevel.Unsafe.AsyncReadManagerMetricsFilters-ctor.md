---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.IO.LowLevel.Unsafe.AsyncReadManagerMetricsFilters-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.IO.LowLevel.Unsafe.AsyncReadManagerMetricsFilters-ctor.html"
source_sha256: 4e09c69dec872aa40b71546fbbb6e5829ae77ce61a5de1b23bc317a290482dd7
---

# AsyncReadManagerMetricsFilters Constructor

## Declaration

```csharp
public AsyncReadManagerMetricsFilters();
```

## Declaration

```csharp
public AsyncReadManagerMetricsFilters(ulong typeID);
```

## Declaration

```csharp
public AsyncReadManagerMetricsFilters(Unity.IO.LowLevel.Unsafe.ProcessingState state);
```

## Declaration

```csharp
public AsyncReadManagerMetricsFilters(Unity.IO.LowLevel.Unsafe.FileReadType readType);
```

## Declaration

```csharp
public AsyncReadManagerMetricsFilters(Unity.IO.LowLevel.Unsafe.Priority priorityLevel);
```

## Declaration

```csharp
public AsyncReadManagerMetricsFilters(Unity.IO.LowLevel.Unsafe.AssetLoadingSubsystem subsystem);
```

### Parameters

| Parameter | Description |
| --- | --- |
| typeID | The YAML Class ID for the asset type to include in the summary calculations. See the [YAML Class ID Reference](../Manual/ClassIDReference.md) page. |
| state | The Processing State to include in the summary calculations. |
| readType | The type of file read (async or sync) to include in the summary calculations. |
| priorityLevel | The priority level to include in the summary calculations. |
| subsystem | The Subsystem 'tag' to include in the summary calculations. |

### Description

Constructor for an instance of the Summary Metrics Filters, used to filter the metrics data that is included in the calculation of a summary.

The constructor takes one value of a filter. To take multiple values for the same filter, you can use the array constructor (below). For multiple filters, use the Set method for additional required filter types.

```csharp
using Unity.IO.LowLevel.Unsafe;
using UnityEngine;

public class GetMetricsSummary : MonoBehaviour
{
#if ENABLE_PROFILER && UNITY_2020_2_OR_NEWER
    public void Start()
    {
        // Create a filter for texture file reads that have been completed
        AsyncReadManagerMetricsFilters m_TextureFilter = new AsyncReadManagerMetricsFilters(AssetLoadingSubsystem.Texture);
        m_TextureFilter.SetStateFilter(ProcessingState.Completed);
    }

#endif
}
```

---

## Declaration

```csharp
public AsyncReadManagerMetricsFilters(ulong[] typeIDs,
ProcessingState[] states,
FileReadType[] readTypes,
Priority[] priorityLevels,
AssetLoadingSubsystem[] subsystems);
```

## Declaration

```csharp
public AsyncReadManagerMetricsFilters(ulong[] typeIDs);
```

## Declaration

```csharp
public AsyncReadManagerMetricsFilters(ProcessingState[] states);
```

## Declaration

```csharp
public AsyncReadManagerMetricsFilters(FileReadType[] readTypes);
```

## Declaration

```csharp
public AsyncReadManagerMetricsFilters(Priority[] priorityLevels);
```

## Declaration

```csharp
public AsyncReadManagerMetricsFilters(AssetLoadingSubsystem[] subsystems);
```

### Parameters

| Parameter | Description |
| --- | --- |
| typeIDs | An array of all the [TypeIDs](../Manual/ClassIDReference.md) to include in the summary calculations. |
| states | An array of all the ProcessingStates to include in the summary calculations. |
| readTypes | An array of all the FileReadTypes to include in the summary calculations. As there are only two options, this is generally unnecesary. |
| priorityLevels | An array of all the Priority levels to include in the summary calculations. As there are only two options, this is generally unnecesary. |
| subsystems | An array of all the Subsystem 'tags' to include in the summary calculations. |

### Description

Constructor for an instance of the Summary Metrics Filters, used to filter the metrics data that is included in the calculation of a summary.

The constructor takes an array of values for a single filter, or for all of the filters. For multiple filters, but not all, use the Set method for additional required filter types.

```csharp
using Unity.IO.LowLevel.Unsafe;
using UnityEngine;

public class GetMetricsSummary : MonoBehaviour
{
#if ENABLE_PROFILER && UNITY_2020_2_OR_NEWER
    public void Start()
    {
        // Create a filter for mesh and texture file reads that have been completed or failed
        AssetLoadingSubsystem[] assetLoadingSubsystems = new AssetLoadingSubsystem[] {AssetLoadingSubsystem.Texture, AssetLoadingSubsystem.Mesh};
        AsyncReadManagerMetricsFilters m_SummaryFilter = new AsyncReadManagerMetricsFilters(assetLoadingSubsystems);
        m_SummaryFilter.SetStateFilter(new ProcessingState[] { ProcessingState.Completed, ProcessingState.Failed });
    }

#endif
}
```
