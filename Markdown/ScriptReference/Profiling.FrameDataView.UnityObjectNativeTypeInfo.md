---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.FrameDataView.UnityObjectNativeTypeInfo.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.FrameDataView.UnityObjectNativeTypeInfo.html"
source_sha256: 5939a33bd875964753a2b5ddea8fe6e25d6a2448b8edebe9849566fa441165d8
---

# UnityObjectNativeTypeInfo

struct in
UnityEditor.Profiling

## Declaration

```csharp

```

### Description

Unity native type information.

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

### Properties

| Property | Description |
| --- | --- |
| [baseNativeTypeIndex](Profiling.FrameDataView.UnityObjectNativeTypeInfo-baseNativeTypeIndex.md) | Base type index. |
| [name](Profiling.FrameDataView.UnityObjectNativeTypeInfo-name.md) | Native type name. |
