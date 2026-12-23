---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.FrameDataView.GfxResourceInfo.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.FrameDataView.GfxResourceInfo.html"
source_sha256: a0c5f9c6f1ae98578695e90c47def01d69307cf432dbd59e33249e859c7191f4
---

# GfxResourceInfo

struct in
UnityEditor.Profiling

## Declaration

```csharp

```

### Description

Provides methods for retrieving graphics resource information.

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

Additional resources: [FrameDataView.GetGfxResourceInfo](Profiling.FrameDataView.GetGfxResourceInfo.md).

### Properties

| Property | Description |
| --- | --- |
| [relatedAllocationRootId](Profiling.FrameDataView.GfxResourceInfo-relatedAllocationRootId.md) | Related native allocation id of the graphics resource. |
| [relatedInstanceId](Profiling.FrameDataView.GfxResourceInfo-relatedInstanceId.md) | Related instance ID of Unity Object. |
