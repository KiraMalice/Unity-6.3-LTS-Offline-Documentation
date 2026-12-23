---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.Profiler.EmitFrameMetaData.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.Profiler.EmitFrameMetaData.html"
source_sha256: efbdb678bd0b131677eb7a5d03d0b8f8ccd781279d73ea2aef2e36e0af367ff5
---

# [Profiler](Profiling.Profiler.md).EmitFrameMetaData

## Declaration

```csharp
public static void EmitFrameMetaData(Guid id,
int tag,
Array data);
```

## Declaration

```csharp
public static void EmitFrameMetaData(Guid id,
int tag,
List<T> data);
```

## Declaration

```csharp
public static void EmitFrameMetaData(Guid id,
int tag,
NativeArray<T> data);
```

### Parameters

| Parameter | Description |
| --- | --- |
| id | Module identifier. Used to distinguish metadata streams between different plugins, packages or modules. |
| tag | Data stream index. |
| data | Binary data. |

### Description

Write metadata associated with the current frame to the Profiler stream.

Use *EmitFrameMetaData* to write arbitrary binary data to the profiler stream. Data must contain only blittable types.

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
        Profiler.EmitFrameMetaData(MyProjectId, TextureInfoTag, new[] { textureInfo });
        Profiler.EmitFrameMetaData(MyProjectId, TextureDataTag, textureData);
    }
}
```

Check whether [Profiler.enabled](Profiling.Profiler-enabled.md) is `true` and, if you use a [ProfilerCategory](Unity.Profiling.ProfilerCategory.md), whether [Profiler.IsCategoryEnabled](Profiling.Profiler.IsCategoryEnabled.md) returns `true`, before you generate and send metadata. This avoids unnecessary overhead when the Profiler is disabled.

```csharp
if (Profiler.enabled && Profiler.IsCategoryEnabled(myCategory))
{
    Profiler.EmitFrameMetaData(...);
}
```

**Note:**
  
Writing large chunks of data might increase the Profiler's overhead and memory usage. Always check if Profiler is [enabled](Profiling.Profiler-enabled.md) before generating data.
When possible, write data in small chunks to reduce memory usage.  
  
Additional resources: [FrameDataView.GetFrameMetaData](Profiling.FrameDataView.GetFrameMetaData.md).
