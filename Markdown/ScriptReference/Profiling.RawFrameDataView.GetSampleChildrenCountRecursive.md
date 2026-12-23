---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.RawFrameDataView.GetSampleChildrenCountRecursive.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.RawFrameDataView.GetSampleChildrenCountRecursive.html"
source_sha256: a7d233fe5e41b2eb4b87d853d1839e0aaf8d1cd8e19bac1528e14ee0b59255c8
---

# [RawFrameDataView](Profiling.RawFrameDataView.md).GetSampleChildrenCountRecursive

## Declaration

```csharp
public int GetSampleChildrenCountRecursive(int sampleIndex);
```

### Parameters

| Parameter | Description |
| --- | --- |
| sampleIndex | Index of the Profiler sample. |

### Returns

**int**
Returns amount of direct and indirect child samples.

### Description

Gets amount of direct and indirect child samples for the specific sample.

Use to quickly advance to the next sibling sample.

```csharp
using UnityEditor.Profiling;

public class Example
{
    public static int SkipAllChildren(RawFrameDataView frameData, int sampleIndex)
    {
        return frameData.GetSampleChildrenCountRecursive(sampleIndex) + sampleIndex + 1;
    }
}
```
