---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.FrameDataView.GfxResourceInfo-relatedInstanceId.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.FrameDataView.GfxResourceInfo-relatedInstanceId.html"
source_sha256: c1b7b2c523f1a51854a55e4d75f02f7a8cebcc9d9f3a30d49090d813ecbdad1b
---

# [FrameDataView.GfxResourceInfo](Profiling.FrameDataView.GfxResourceInfo.md).relatedInstanceId

## Declaration

```csharp
public int relatedInstanceId;
```

### Description

Related instance ID of Unity Object.

Graphics resource might be related to the specific Unity Object such as Texture2D, RenderTexture.
If *relatedInstanceId* isn't zero use FrameData.GetUnityObjectInfo to obtain further information about Unity Object.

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
