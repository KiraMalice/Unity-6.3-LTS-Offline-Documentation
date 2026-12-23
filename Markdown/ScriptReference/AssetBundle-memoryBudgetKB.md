---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetBundle-memoryBudgetKB.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetBundle-memoryBudgetKB.html"
source_sha256: 103bdc886a2e7eb1f8ad81527771357641897b660400be0de8456b58818f95cb
---

# [AssetBundle](AssetBundle.md).memoryBudgetKB

## Declaration

```csharp
public static uint memoryBudgetKB;
```

### Description

Controls the size of the shared AssetBundle loading cache. Default value is 1MB.

Depending on your AssetBundle build and load strategy, sections of the AssetBundle file may be accessed multiple times. To improve loading performance, the AssetBundle loading cache stores recently accessed pages of the AssetBundle file.
The default cache size should be sufficient in most cases, but the optimal cache size may vary depending on your workload. The optimal size can be determined by measuring how different cache sizes affect the AssetBundle loading times of your specific workload. If you load lots of small objects (e.g. 100 addressable prefabs) individually out of an AssetBundle, a larger cache would likely improve performance since future reads of other objects might reuse cached pages.
If your AssetBundle consists of fewer large objects, or if you read all your objects simultaneously with functions like [AssetBundle.LoadAll](AssetBundle.LoadAll.md), a larger cache may not help since the cached pages will likely not be revisited.
