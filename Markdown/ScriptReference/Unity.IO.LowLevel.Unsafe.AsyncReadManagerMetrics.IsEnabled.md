---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.IO.LowLevel.Unsafe.AsyncReadManagerMetrics.IsEnabled.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.IO.LowLevel.Unsafe.AsyncReadManagerMetrics.IsEnabled.html"
source_sha256: 2c93a81dd12dee3aae9d612e479331bf375a5cacbb5f2b0aacef11ffa9225c44
---

# [AsyncReadManagerMetrics](Unity.IO.LowLevel.Unsafe.AsyncReadManagerMetrics.md).IsEnabled

## Declaration

```csharp
public static bool IsEnabled();
```

### Returns

**bool**
True, if the metrics system of the AsyncReadManager is currently recording data; false, otherwise.

### Description

Reports whether the metrics system for the [AsyncReadManager](Unity.IO.LowLevel.Unsafe.AsyncReadManager.md) is currently recording data.

Start metrics collection with [StartCollectingMetrics](Unity.IO.LowLevel.Unsafe.AsyncReadManagerMetrics.StartCollectingMetrics.md) and end recording with [StopCollectingMetrics](Unity.IO.LowLevel.Unsafe.AsyncReadManagerMetrics.StopCollectingMetrics.md). You can also enable metrics collection when your program first launches using the command-line argument "-enable-file-read-metrics". You can only collect metrics in development builds.
