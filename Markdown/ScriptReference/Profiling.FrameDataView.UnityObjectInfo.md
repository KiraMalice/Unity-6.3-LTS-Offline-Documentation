---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.FrameDataView.UnityObjectInfo.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.FrameDataView.UnityObjectInfo.html"
source_sha256: e4cc8f05a6ce237d04c9e4961dd558959b329ad6d8e2fa5ab11b6b168ec4ef6a
---

# UnityObjectInfo

struct in
UnityEditor.Profiling

## Declaration

```csharp

```

### Description

Unity Object information.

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
| [allocationRootId](Profiling.FrameDataView.UnityObjectInfo-allocationRootId.md) | The native allocation ID of this Unity Object. |
| [name](Profiling.FrameDataView.UnityObjectInfo-name.md) | Name of UnityEngine.Object instance. |
| [nativeTypeIndex](Profiling.FrameDataView.UnityObjectInfo-nativeTypeIndex.md) | Native type index of the object instance. |
| [relatedGameObjectEntityId](Profiling.FrameDataView.UnityObjectInfo-relatedGameObjectEntityId.md) | The EntityId of a related Unity Object. |
