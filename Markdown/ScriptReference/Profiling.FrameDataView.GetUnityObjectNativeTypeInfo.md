---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.FrameDataView.GetUnityObjectNativeTypeInfo.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.FrameDataView.GetUnityObjectNativeTypeInfo.html"
source_sha256: 63293ff6ce3007449df05d4c134d66aacb69694b0ec4ecc26b9ddd47302c47c0
---

# [FrameDataView](Profiling.FrameDataView.md).GetUnityObjectNativeTypeInfo

## Declaration

```csharp
public bool GetUnityObjectNativeTypeInfo(int nativeTypeIndex,
out Profiling.FrameDataView.UnityObjectNativeTypeInfo info);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nativeTypeIndex | Native type index. |
| info | Native type information output struct with name and other attributes. |

### Returns

**bool**
Returns true if type information is available.

### Description

Gets native Unity type intormation.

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
