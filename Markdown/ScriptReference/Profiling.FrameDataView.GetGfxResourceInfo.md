---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.FrameDataView.GetGfxResourceInfo.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.FrameDataView.GetGfxResourceInfo.html"
source_sha256: dbbf71041969fcd013377071cdc0f70564e14c3f8299984f15458d59ba33a223
---

# [FrameDataView](Profiling.FrameDataView.md).GetGfxResourceInfo

## Declaration

```csharp
public bool GetGfxResourceInfo(ulong gfxResourceId,
out Profiling.FrameDataView.GfxResourceInfo info);
```

### Parameters

| Parameter | Description |
| --- | --- |
| gfxResourceId | Graphics resource identifier. |
| info | Graphics resource information output struct with instance ID and other attributes. |

### Returns

**bool**
Returns true if resource exists in the frame and the information is available.

### Description

Gets information for a given graphics resource identifier.

Use this function to retrieve information about related Unity Objects for the graphics resource in the Profiler capture. On the Render Thread, the Profiler capture can be associated with a graphics resource representing a Texture, RenderTexture, Mesh Asset, or other graphics resource. This information is included as part of the sample metadata; you can use the [RawFrameDataView.GetSampleMetadataAsInt](Profiling.RawFrameDataView.GetSampleMetadataAsInt.md) or HierarchyFrameDataView.GetItemInstanceID functions to retrieve this metadata.

```csharp
using UnityEditorInternal;
using UnityEditor.Profiling;

public class Example
{
    public static string GetGfxResourceName(int frame, ulong gfxResourceId)
    {
        using (var frameData = ProfilerDriver.GetRawFrameDataView(frame, 0))
        {
            if (frameData.GetGfxResourceInfo(gfxResourceId, out var info))
            {
                if (frameData.GetUnityObjectInfo(info.relatedInstanceId, out var objectInfo))
                    return objectInfo.name;
            }
            return "N/A";
        }
    }
}
```
