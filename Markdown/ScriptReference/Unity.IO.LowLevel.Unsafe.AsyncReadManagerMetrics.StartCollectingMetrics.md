---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.IO.LowLevel.Unsafe.AsyncReadManagerMetrics.StartCollectingMetrics.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.IO.LowLevel.Unsafe.AsyncReadManagerMetrics.StartCollectingMetrics.html"
source_sha256: d0944acdee3a8c2880d57eda2c03bab274608afc00fa0c5d99239cae5045bd4d
---

# [AsyncReadManagerMetrics](Unity.IO.LowLevel.Unsafe.AsyncReadManagerMetrics.md).StartCollectingMetrics

## Declaration

```csharp
public static void StartCollectingMetrics();
```

### Description

Begin recording metrics data for [AsyncReadManager](Unity.IO.LowLevel.Unsafe.AsyncReadManager.md) read operations.

Stop collection with [StopCollectingMetrics](Unity.IO.LowLevel.Unsafe.AsyncReadManagerMetrics.StopCollectingMetrics.md).
You can also enable metrics collection when your program first launches using the command-line argument "-enable-file-read-metrics".
Additional resources:: [IsEnabled](Unity.IO.LowLevel.Unsafe.AsyncReadManagerMetrics.IsEnabled.md)
