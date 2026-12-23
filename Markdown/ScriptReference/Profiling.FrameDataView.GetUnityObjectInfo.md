---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.FrameDataView.GetUnityObjectInfo.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.FrameDataView.GetUnityObjectInfo.html"
source_sha256: 3154a861516358508d1fbe8770d87f1791ee83a1e78a1955c688281e0af62c5f
---

# [FrameDataView](Profiling.FrameDataView.md).GetUnityObjectInfo

## Declaration

```csharp
Obsolete 


public bool GetUnityObjectInfo(int instanceId,
out Profiling.FrameDataView.UnityObjectInfo info);
```

### Parameters

| Parameter | Description |
| --- | --- |
| instanceId | UnityEngine.Object instance identifier. |
| info | UnityEngine.Object information output struct with name and other attributes. |

### Returns

**bool**
Returns true if instanceId exists in the frame and object information is available.

### Description

Gets the UnityEngine.Object information for a given Instance ID.

Obtains information about the UnityEngine.Object instance in the profiler capture.  
  
The Profiler sample can be associated with an instance of an object instance that represents an Asset, a GameObject, or anything that is derived from UnityEngine.Object.  
This information is available as a part of sample metadata. To get this metadata you can use [RawFrameDataView.GetSampleMetadataAsInt](Profiling.RawFrameDataView.GetSampleMetadataAsInt.md) or HierarchyFrameDataView.GetItemInstanceID.

```csharp
using UnityEditorInternal;
using UnityEditor.Profiling;

public class Example
{
    public static string GetInstanceName(int frame, int instanceId)
    {
        using (var frameData = ProfilerDriver.GetRawFrameDataView(frame, 0))
        {
            if (!frameData.GetUnityObjectInfo(instanceId, out var info))
                return "N/A";
            return (frameData.GetUnityObjectNativeTypeInfo(info.nativeTypeIndex, out var typeInfo)) ? typeInfo.name + ": " + info.name : info.name;
        }
    }
}
```

Additional resources: [RawFrameDataView.GetSampleMetadataAsInt](Profiling.RawFrameDataView.GetSampleMetadataAsInt.md), HierarchyFrameDataView.GetItemInstanceID, [Object.GetInstanceID](Object.GetInstanceID.md).
