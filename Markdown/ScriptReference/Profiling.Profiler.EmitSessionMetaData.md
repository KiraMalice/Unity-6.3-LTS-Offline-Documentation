---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.Profiler.EmitSessionMetaData.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.Profiler.EmitSessionMetaData.html"
source_sha256: 1f59a4045eae1f3bc120b8ccff90a939b58d17ecaf17824a87619b1268420e19
---

# [Profiler](Profiling.Profiler.md).EmitSessionMetaData

## Declaration

```csharp
public static void EmitSessionMetaData(Guid id,
int tag,
Array data);
```

## Declaration

```csharp
public static void EmitSessionMetaData(Guid id,
int tag,
List<T> data);
```

## Declaration

```csharp
public static void EmitSessionMetaData(Guid id,
int tag,
NativeArray<T> data);
```

### Parameters

| Parameter | Description |
| --- | --- |
| id | Unique identifier associated with the data. |
| tag | Data stream index. |
| data | Binary data. |

### Description

Write metadata associated with the whole Profiler session capture.

Use *EmitSessionMetaData* to write arbitrary binary data that should be available for all frames of this session. Data must contain only blittable types.  
  
If the information you want to store in the Profiler meta data might change from frame to frame, consider using [EmitFrameMetaData](Profiling.Profiler.EmitFrameMetaData.md) instead.

```csharp
using System;
using System.Diagnostics;
using Unity.Collections;
using UnityEngine;
using UnityEngine.Profiling;

public class Example
{
    public struct TextureInfo
    {
        public int format;
        public int w;
        public int h;
    }

    public static readonly Guid MyProjectId = new Guid("7E1DEA84-51F1-477A-82B5-B5C57AC1EBF7");
    public static readonly int TextureInfoTag = 0;
    public static readonly int TextureDataTag = 1;

    [Conditional("ENABLE_PROFILER")]
    public void EmitTextureToProfilerStream(Texture2D t)
    {
        if (!Profiler.enabled)
            return;
        TextureInfo textureInfo = new TextureInfo() { format = (int)t.format, w = t.width, h = t.height };
        NativeArray<byte> textureData = t.GetRawTextureData<byte>();
        Profiler.EmitSessionMetaData(MyProjectId, TextureInfoTag, new[] { textureInfo });
        Profiler.EmitSessionMetaData(MyProjectId, TextureDataTag, textureData);
    }
}
```

Make sure that [Profiler.enabled](Profiling.Profiler-enabled.md) is `true` before you send session-wide metadata, so that the metadata is serialized to the data stream.

```csharp
if (Profiler.enabled && Profiler.IsCategoryEnabled(myCategory))
{
    Profiler.EmitSessionMetaData(...);
}
```

**Note:**
  
Writing large chunks of data might increase the Profiler's overhead and memory usage. Always check if Profiler is [enabled](Profiling.Profiler-enabled.md) before generating data.
When possible, write data in small chunks to reduce memory usage.  
  
Additional resources: [FrameDataView.GetSessionMetaData](Profiling.FrameDataView.GetSessionMetaData.md).
